"""Content repair: one additional fourth round for already triplicated endpoints; three new robots rounds for Docker."""
import probe,time,json,concurrent.futures
P=probe.ROOT
while not (P/'main_done').exists():time.sleep(5)
time.sleep(180)
es=json.loads((P/'endpoints.json').read_text());choices=[]
for host,path in [('nyaa.si','/'),('gist.github.com','/discover'),('www.docker.com','/robots.txt')]:
 e=next((x for x in es if x['hostname']==host and x['ip_origin']=='doh_original' and ':' not in x['ip']),None)
 if e:choices.append(dict(e,path=path))
def work(e):
 rounds=[4,5,6] if e['hostname']=='www.docker.com' else [4]
 for n in rounds:
  modes=[('omit',None)]+[('replace',v) for v in e['replacement_sni']]+[('original',e['hostname'])];reset=False
  for mode,sni in modes:
   r=probe.request(e['hostname'],e['ip'],sni,e['path'],cap=65536);r.pop('_body',None);r.update(mode=mode,round=n,ip_origin=e['ip_origin'],experiment='content_validation_followup_180s');probe.log('confirm.jsonl',r)
   if r.get('error_type')=='SSLCertVerificationError':
    q=probe.request(e['hostname'],e['ip'],sni,e['path'],insecure=True,cap=65536);q.pop('_body',None);q.update(mode=mode,round=n,ip_origin=e['ip_origin'],experiment='content_validation_followup_180s',diagnostic_retry=True,strict_probe_error=r['certificate_validation']);probe.log('confirm.jsonl',q)
   reset|=r.get('error_type')=='ConnectionResetError'
   print(n,e['hostname'],mode,r.get('http',{}).get('status'),r.get('http',{}).get('html_titles'),r.get('error'),flush=True);time.sleep(1)
  if n!=rounds[-1]:time.sleep(180 if reset else 2)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:list(ex.map(work,choices))
(P/'content_done').write_text(probe.now())
