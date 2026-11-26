import json,pathlib,re,fnmatch,tomllib,ipaddress,concurrent.futures,time,random
import probe
P=probe.ROOT;OLD=P.parent/'sni-study-20261126'
AR='https://github.com/URenko/Accesser/blob/8602c3e6a50e0d51345aecca8860a59b87d70762/accesser/rules.toml'
DS='https://github.com/Blue-Frontier/ds-core/blob/8882b035d859d0f9769df8eeb5d18fdb0e59f85a/core/src/config/index.js'
def match(h,p):
 if p.startswith('^'):
  try:return re.fullmatch(p,h) is not None
  except re.error:return False
 return fnmatch.fnmatch(h,p) or (p.startswith('.') and (h.endswith(p) or h==p[1:]))
def build():
 old={x['hostname']:x for x in json.loads((OLD/'candidates.json').read_text())};rules=tomllib.loads((OLD/'sources/Accesser-rules.txt').read_text());ds=(OLD/'sources/core-defaults.txt').read_text();snis=[]
 for m in re.finditer(r"^    '([^']+)': \{(.*?)(?=^    '[^']+': \{|\Z)",ds,re.M|re.S):
  sn=re.search(r"\bsni: '([^']*)'",m[2])
  if sn and '@' not in sn[1]:snis.append((m[1],sn[1]))
 out=[]
 paths={
 'gist.github.com':('/discover','page'), 'scratch.mit.edu':('/','page'),
 'ajax.googleapis.com':('/ajax/libs/jquery/3.7.1/jquery.min.js','javascript'),
 'fonts.googleapis.com':('/css?family=Roboto','css'),
 'fonts.gstatic.com':('/s/roboto/v20/KFOmCnqEu92Fr1Mu4mxK.woff2','font'),
 'cdn.jsdelivr.net':('/npm/jquery@3.7.1/dist/jquery.min.js','javascript'),
 'fastly.jsdelivr.net':('/npm/jquery@3.7.1/dist/jquery.min.js','javascript'),
 'registry.npmjs.org':('/is-number/latest','json'),
 'repo1.maven.org':('/maven2/org/json/json/20240303/json-20240303.pom','xml'),
 'maxcdn.bootstrapcdn.com':('/bootstrap/3.3.7/css/bootstrap.min.css','css'),
 'img.shields.io':('/badge/SNI-test-blue','svg'),
 'i.ytimg.com':('/vi/jNQXAC9IVRw/default.jpg','image'),
 'opengraph.githubassets.com':('/1/github/gitignore','image'),
 'gravatar.com':('/avatar/00000000000000000000000000000000?d=identicon&s=32','image'),
 'store.akamai.steamstatic.com':('/public/shared/css/motiva_sans.css','css'),
 'cdn.steamcommunity.com':('/public/shared/css/motiva_sans.css','css'),
 'community.cloudflare.steamstatic.com':('/public/shared/css/motiva_sans.css','css'),
 'steamcdn-a.akamaihd.net':('/client/installer/steamcmd_linux.tar.gz','download'),
 'a.pixiv.org':('/','diagnostic_root'),
 }
 for x in json.loads((OLD/'candidate_inventory.json').read_text()):
  h=x['hostname'];c=dict(old.get(h,{'hostname':h,'service':'Other','path':'/','resource_kind':'page','replacement_sni':[],'source_urls':x['source_urls'],'ip_alias':None}));c['prior_source_only']=not x['selected_for_test'];c['source_urls']=list(dict.fromkeys(c['source_urls']+x['source_urls']));c['replacement_sni']=list(c.get('replacement_sni',[]));c['ip_aliases']=[]
  if c.get('ip_alias'):c['ip_aliases'].append(c['ip_alias'])
  for k,v in rules['alter_hostname'].items():
   if match(h,k) and v!=h:c['replacement_sni'].append(v)
  for k,v in snis:
   if match(h,k) and v and v!=h:c['replacement_sni'].append(v);c['source_urls'].append(DS)
  for k,v in rules['hosts'].items():
   if match(h,k):c['ip_aliases'].append(v)
  c['replacement_sni']=list(dict.fromkeys(c['replacement_sni']))[:2];c['ip_aliases']=list(dict.fromkeys(c['ip_aliases']))[:1];c['source_urls']=list(dict.fromkeys(c['source_urls']))
  if h in paths:c['path'],c['resource_kind']=paths[h]
  if re.fullmatch(r'avatars[0-3]\.githubusercontent\.com',h):c['path']='/u/1?v=4';c['resource_kind']='image'
  if h=='www.google.com' or h=='google.com':c['path']='/robots.txt';c['resource_kind']='robots'
  out.append(c)
 probe.dump('candidates.json',out);print('SELECTED',len(out),'previously untested',sum(c['prior_source_only'] for c in out),flush=True)
def prepare_one(c):
 ips=[]
 for typ in ['A','AAAA']:
  answers=probe.dns(c['hostname'],typ);c[typ]=answers
  for ip in answers[:2 if typ=='A' else 1]:ips.append((ip,'doh_original'))
 for alias in c.get('ip_aliases',[]):
  try:ipaddress.ip_address(alias);extra=[alias]
  except ValueError:extra=probe.dns(alias,'A')[:1]
  for ip in extra:
   if ip not in [v[0] for v in ips]:ips.append((ip,'rule_override:'+alias))
 es=[];c['excluded_addresses']=[]
 for ip,origin in ips:
  try:
   if not ipaddress.ip_address(ip).is_global:c['excluded_addresses'].append({'ip':ip,'reason':'non-public/sinkhole address; not probed'});continue
  except ValueError:continue
  es.append(dict(c,ip=ip,ip_origin=origin))
 probe.log('resolved.jsonl',c);probe.log('endpoint_batches.jsonl',{'hostname':c['hostname'],'endpoints':es});print('DNS',c['hostname'],len(es),flush=True);return c,es
def prepare():
 cs=json.loads((P/'candidates.json').read_text());rs=[];es=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  for c,batch in ex.map(prepare_one,cs):rs.append(c);es+=batch
 probe.dump('resolved_candidates.json',rs);probe.dump('endpoints.json',es)
def single(e,n,mode,sni):
 r=probe.request(e['hostname'],e['ip'],sni,e['path'],cap=32768,extra_headers=e.get('request_headers'));body=r.pop('_body',b'');r.update(mode=mode,round=n,ip_origin=e['ip_origin'],experiment='expanded_screen',phase='chain_verified_then_original_hostname_check',body_bytes_captured=len(body));probe.log('probes.jsonl',r)
 if r.get('error_type')=='SSLCertVerificationError':
  q=probe.request(e['hostname'],e['ip'],sni,e['path'],insecure=True,cap=32768,extra_headers=e.get('request_headers'));q.pop('_body',None);q.update(mode=mode,round=n,ip_origin=e['ip_origin'],experiment='expanded_screen',diagnostic_retry=True,strict_probe_error=r['certificate_validation']);probe.log('probes.jsonl',q)
 print(n,e['hostname'],e['ip'],mode,r.get('http',{}).get('status'),r.get('error_type'),r['certificate_validation'],flush=True);time.sleep(.6)
def run_group(task):
 items,n=task
 if items[0]['ip'] in ['151.101.2.133','172.182.252.133']:
  while not (P/'ssl_focus_done').exists():time.sleep(2)
 group=list(items);random.Random(items[0]['ip']+str(n)).shuffle(group)
 for e in group:
  modes=[('omit',None)]+[('replace',v) for v in e.get('replacement_sni',[])];random.Random(e['hostname']+str(n)).shuffle(modes);modes.append(('original',e['hostname']))
  for mode,sni in modes:single(e,n,mode,sni)
def run():
 groups={}
 for e in json.loads((P/'endpoints.json').read_text()):groups.setdefault(e['ip'],[]).append(e)
 for n in range(1,4):
  with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:list(ex.map(run_group,[(g,n) for g in sorted(groups.values(),key=lambda g:(g[0]['ip'] in ['151.101.2.133','172.182.252.133'],len(g)))]))
  if n<3:print('GLOBAL ROUND COOLDOWN 75s',flush=True);time.sleep(75)
if __name__=='__main__':
 import sys
 {'build':build,'prepare':prepare,'run':run}[sys.argv[1]]()
