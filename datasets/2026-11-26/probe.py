#!/usr/bin/env python3
"""Direct TCP TLS probes; never uses environment proxies or changes system settings."""
import zlib,re,socket,ssl,http.client,json,time,datetime,pathlib,hashlib,platform,subprocess,os,random,concurrent.futures,threading,urllib.parse,warnings
warnings.filterwarnings('ignore',category=DeprecationWarning)
ROOT=pathlib.Path(__file__).resolve().parent
LOCK=threading.Lock()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(name,obj): (ROOT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
def log(name,obj):
 with LOCK:
  with (ROOT/'raw'/name).open('a') as f:f.write(json.dumps(obj,ensure_ascii=False)+'\n')
def context(insecure=False):
 c=ssl.create_default_context();c.check_hostname=False
 if insecure:c.verify_mode=ssl.CERT_NONE
 c.minimum_version=ssl.TLSVersion.TLSv1_2;c.set_alpn_protocols(['http/1.1']);return c
def hello(sni):
 i,o=ssl.MemoryBIO(),ssl.MemoryBIO();s=context().wrap_bio(i,o,server_side=False,server_hostname=sni)
 try:s.do_handshake()
 except ssl.SSLWantReadError:pass
 b=o.read();p=5+4+2+32;p+=1+b[p];p+=2+int.from_bytes(b[p:p+2],'big');p+=1+b[p];end=p+2+int.from_bytes(b[p:p+2],'big');p+=2;ext=[];server_names=[]
 while p<end:
  t=int.from_bytes(b[p:p+2],'big');n=int.from_bytes(b[p+2:p+4],'big');v=b[p+4:p+4+n];ext.append(t)
  if t==0:server_names.append(v[5:].decode())
  p+=4+n
 return {'sni':sni,'extension_ids':ext,'server_names':server_names,'clienthello_hex':b.hex()}
def request(host,ip,sni,path='/',insecure=False,accept='*/*',cap=65536,extra_headers=None):
 r={'hostname':host,'ip':ip,'family':6 if ':' in ip else 4,'port':443,'sni':sni,'path':path,'tested_at':now(),'insecure_probe':insecure,'tcp_established':False,'tls_completed':False,'certificate_validation':{'chain':None,'original_hostname':None},'proxy':False};s=None;stage='tcp';start=time.monotonic()
 try:
  s=socket.create_connection((ip,443),6);s.settimeout(8);r['tcp_established']=True;r['local_address']=s.getsockname();stage='tls'
  ctx=context(insecure)
  def msg_callback(conn,direction,version,content_type,msg_type,data):
   if direction=='write' and int(content_type)==22 and int(msg_type)==1:r['actual_clienthello_hex']=data.hex()
  ctx._msg_callback=msg_callback
  s=ctx.wrap_socket(s,server_hostname=sni);r['tls_completed']=True;r['tls_version']=s.version();r['alpn']=s.selected_alpn_protocol();r['cipher']=s.cipher()
  der=s.getpeercert(binary_form=True);fp=hashlib.sha256(der).hexdigest();pem=ROOT/'certs'/(fp+'.pem');pem.write_text(ssl.DER_cert_to_PEM_cert(der));cert=ssl._ssl._test_decode_cert(str(pem));r['certificate']={'sha256':fp,'san':cert.get('subjectAltName',[]),'issuer':cert.get('issuer'),'notBefore':cert.get('notBefore'),'notAfter':cert.get('notAfter'),'pem':str(pem.relative_to(ROOT))};r['certificate_validation']['chain']=None if insecure else True
  try:ssl.match_hostname(cert,host);r['certificate_validation']['original_hostname']=True
  except ssl.CertificateError as e:r['certificate_validation'].update(original_hostname=False,error=str(e));r['insecure_probe']=True
  stage='http';extra=''.join(f'{k}: {v}\r\n' for k,v in (extra_headers or {}).items());r['extra_request_headers']=extra_headers or {};s.sendall((f'GET {path} HTTP/1.1\r\nHost: {host}\r\nUser-Agent: SNI-Research/1.0\r\nAccept: {accept}\r\nAccept-Encoding: identity\r\n{extra}Connection: close\r\n\r\n').encode());h=http.client.HTTPResponse(s);h.begin();r['http']={'status':h.status,'location':h.getheader('Location'),'content_type':h.getheader('Content-Type'),'body_read_complete':False};body=b'';deadline=time.monotonic()+8
  while len(body)<cap:
   s.settimeout(max(0.2,deadline-time.monotonic()))
   try:part=h.read1(min(16384,cap-len(body)))
   except (TimeoutError,socket.timeout):r['body_read_error']='timeout';break
   if not part:break
   body+=part
   if time.monotonic()>deadline:r['body_read_error']='deadline';break
  wire_body=body;enc=(h.getheader('Content-Encoding') or '').lower();r['wire_body_sha256']=hashlib.sha256(wire_body).hexdigest();r['wire_bytes_read']=len(wire_body)
  if enc=='gzip' or (wire_body.startswith(b'\x1f\x8b') and 'html' in (h.getheader('Content-Type') or '')):
   try:body=zlib.decompressobj(16+zlib.MAX_WBITS).decompress(wire_body,262144);r['decoded_content_encoding']='gzip'
   except zlib.error as e:r['decode_error']=str(e)
  r['http']={'status':h.status,'location':h.getheader('Location'),'content_type':h.getheader('Content-Type'),'headers':{k:v for k,v in h.getheaders() if k.lower() not in ['set-cookie']},'bytes_read':len(body),'body_truncated_possible':len(body)==cap,'sha256':hashlib.sha256(body).hexdigest(),'body_magic_hex':body[:16].hex(),'html_titles':re.findall(r'<title[^>]*>(.*?)</title>',body.decode('utf-8','replace'),re.I|re.S),'semantic_markers':[x for x in ['Steam','steamcommunity','GitHub','github','pixiv','Pixiv','Wikipedia','wikimedia','MediaWiki','Scratch','V2EX','BBC','Internet Archive','Just a moment','captcha','Access Denied','server_time','Python','font-face'] if x.encode() in body],'sample':body[:8192].decode('utf-8','replace')};r['_body']=body
 except Exception as e:
  r.update(error_stage=stage,error_type=type(e).__name__,error=str(e),errno=getattr(e,'errno',None))
  if isinstance(e,ssl.SSLCertVerificationError):r['certificate_validation'].update(chain=False,error=e.verify_message,verify_code=e.verify_code)
 finally:
  if s:s.close()
 r['duration_s']=round(time.monotonic()-start,3);return r
DOH=['104.16.248.249','104.16.249.249']
def dns(host,typ):
 for ip in DOH:
  r=request('cloudflare-dns.com',ip,None,'/dns-query?'+urllib.parse.urlencode({'name':host,'type':typ}),accept='application/dns-json');body=r.pop('_body',b'');r.update(query_name=host,query_type=typ)
  if r.get('http',{}).get('status')==200 and r['certificate_validation']=={'chain':True,'original_hostname':True}:
   try:
    j=json.loads(body);r['dns']=j;r['authenticated']=True;log('dns.jsonl',r);return [x['data'] for x in j.get('Answer',[]) if x['type']==(1 if typ=='A' else 28)]
   except Exception as e:r['parse_error']=str(e)
  r['authenticated']=False;log('dns.jsonl',r)
 return []
def env():
 d={'time':now(),'timezone':time.tzname,'platform':platform.platform(),'python':platform.python_version(),'openssl':ssl.OPENSSL_VERSION,'proxy_environment':{k:v.split('://')[-1].split('@')[-1] for k,v in os.environ.items() if 'proxy' in k.lower()},'probe_proxy':False,'transparent_middlebox':'unknown','dns':'authenticated Cloudflare DoH, no SNI, original hostname verification','ca_paths':str(ssl.get_default_verify_paths())}
 for cmd in [['ip','-brief','address'],['ip','route'],['ip','-6','route'],['curl','--version'],['openssl','version'],['cat','/etc/os-release'],['cat','/etc/resolv.conf']]:
  d[' '.join(cmd)]=subprocess.run(cmd,capture_output=True,text=True).stdout
 dump('environment.json',d)
 for ip in DOH:
  r=request('cloudflare-dns.com',ip,None,'/cdn-cgi/trace');r.pop('_body',None);log('egress.jsonl',r)
def prepare():
 cs=json.loads((ROOT/'candidates.json').read_text());endpoints=[]
 for c in cs:
  ips=[]
  for typ in ['A','AAAA']:
   a=dns(c['hostname'],typ);c[typ]=a
   ips += [(ip,'doh_original') for ip in a[:2 if typ=='A' else 1]]
  if c.get('ip_alias'):
   alias=c['ip_alias']
   try:socket.inet_pton(socket.AF_INET,alias);extra=[alias]
   except OSError:extra=dns(alias,'A')[:1]
   for ip in extra:
    if ip not in [x[0] for x in ips]:ips.append((ip,'rule_override:'+alias))
  for ip,origin in ips:endpoints.append(dict(c,ip=ip,ip_origin=origin))
  print('DNS',c['hostname'],ips,flush=True)
 dump('resolved_candidates.json',cs);dump('endpoints.json',endpoints)
def probe_endpoint(e,roundno):
 modes=[('original',e['hostname']),('omit',None)]+[('replace',v) for v in e.get('replacement_sni',[])]
 random.Random(e['hostname']+e['ip']+str(roundno)).shuffle(modes)
 for mode,sni in modes:
  r=request(e['hostname'],e['ip'],sni,e['path'],extra_headers=e.get('request_headers'));r.pop('_body',None);r.update(mode=mode,round=roundno,ip_origin=e['ip_origin']);log('probes.jsonl',r)
  if r.get('error_type')=='SSLCertVerificationError':
   q=request(e['hostname'],e['ip'],sni,e['path'],insecure=True,extra_headers=e.get('request_headers'));q.pop('_body',None);q.update(mode=mode,round=roundno,ip_origin=e['ip_origin'],diagnostic_retry=True);log('probes.jsonl',q)
  print(roundno,e['hostname'],e['ip'],mode,r.get('http',{}).get('status'),r.get('error_type'),flush=True);time.sleep(1)
def run():
 es=json.loads((ROOT/'endpoints.json').read_text())
 # Parallelize distinct destination IPs only; serialize all hostnames sharing an IP.
 groups={}
 for e in es:groups.setdefault(e['ip'],[]).append(e)
 def group(items,n):
  for e in items:probe_endpoint(e,n)
 for n in range(1,4):
  with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(lambda x:group(x,n),groups.values()))
  if n<3:print('round cooldown 65s',flush=True);time.sleep(65)
if __name__=='__main__':
 import sys
 action=sys.argv[1] if len(sys.argv)>1 else 'run'
 if action=='environment':env();dump('clienthello_verification.json',[hello('github.com'),hello(None),hello('baidu.com')])
 elif action=='prepare':prepare()
 elif action=='run':run()
