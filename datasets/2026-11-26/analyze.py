import json,pathlib,re,collections,datetime
P=pathlib.Path(__file__).resolve().parent;OLD=P.parent/'sni-study-20261126'
def read(f):return json.loads((P/f).read_text())
def write(f,v):(P/f).write_text(json.dumps(v,ensure_ascii=False,indent=2))
def loadrows():
 out=[]
 for file in ['probes.jsonl','confirm.jsonl']:
  p=P/'raw'/file
  if p.exists():
   for i,l in enumerate(p.read_text().splitlines(),1):
    x=json.loads(l);x['evidence_ref']=f'raw/{file}:{i}';out.append(x)
 return out
def content(r,c):
 h=r.get('http',{});s=h.get('sample','');sl=s.lower();ct=(h.get('content_type') or '').lower();status=h.get('status');k=c.get('resource_kind','page');host=c['hostname'];magic=h.get('body_magic_hex','')
 if status==204 and k=='204':return True,'expected 204 endpoint'
 if status!=200:return False,f'HTTP {status}; redirect/error/auth statuses not application recovery'
 if re.search(r'<title[^>]*>[^<]*(just a moment|access denied|forbidden|error|security check|attention required|log ?in|sign ?in|登录)',sl):return False,'challenge/error/login title'
 if k=='diagnostic_root':return False,'diagnostic root has no validated resource'
 if k=='image':return ('image/' in ct and (magic.startswith(('ffd8ff','89504e47','47494638','00000100','52494646')) or '<svg' in sl)),'known image path + MIME + file signature'
 if k=='svg':return '<svg' in sl and ('svg' in ct or 'xml' in ct),'SVG syntax and MIME'
 if k=='css':return 'css' in ct and '{' in s,'CSS syntax and MIME'
 if k=='javascript':return ('javascript' in ct or 'text/plain' in ct) and any(z in sl for z in ['jquery','function','copyright']),'known JS resource marker'
 if k=='font':return magic.startswith(('774f4632','774f4646')),'WOFF/WOFF2 signature'
 if k=='download':return magic.startswith(('504b0304','1f8b')),'ZIP/gzip signature; capped download only'
 if r['path']=='/robots.txt':return 'user-agent:' in sl,'robots.txt syntax; this resource only'
 if k=='robots':return 'user-agent:' in sl,'robots.txt syntax, only this public resource'
 if k=='xml':return '<project' in sl and ('<artifactid>' in sl),'known Maven POM structure'
 if k=='json':
  try:j=json.loads(s)
  except:return False,'JSON parse incomplete/invalid'
  if host=='api.steampowered.com' and r['path']=='/ISteamWebAPIUtil/GetServerInfo/v1/':return isinstance(j,dict) and isinstance(j.get('servertime'),int) and isinstance(j.get('servertimestring'),str),'Steam GetServerInfo time fields'
  return isinstance(j,dict) and ('response' in j or 'name' in j),'public API JSON structure'
 if k=='text':
  if 'gitignore' in r['path']:return '__pycache__' in s or 'Byte-compiled' in s,'Python gitignore structure'
  if 'steam_client' in r['path']:return 'steam' in sl or 'version' in sl,'Steam manifest'
  return 'text/plain' in ct and len(s)>5 and '<html' not in sl,'public text endpoint'
 if 'html' not in ct:return False,'no known resource validator for MIME'
 title=re.search(r'<title[^>]*>(.*?)</title>',s,re.I|re.S);title=re.sub(r'\s+',' ',title[1]).strip() if title else '';title=title or ' '.join(h.get('html_titles',[]))
 if re.search(r'just a moment|access denied|forbidden|security check|attention required|log ?in|sign ?in|登录',title,re.I):return False,'challenge/error/login title'
 brands=[]
 mapping={'vuejs':['vue.js'],'appcenter':['app center'],'nyaa':['nyaa'],'github':['github','gitignore'],'steam':['steam'],'pixiv':['pixiv'],'pximg':['pixiv'],'wikipedia':['wikipedia'],'wikimedia':['wikimedia'],'mediawiki':['mediawiki'],'wikidata':['wikidata'],'wikibooks':['wikibooks'],'wikiquote':['wikiquote'],'wikinews':['wikinews'],'wiktionary':['wiktionary'],'wikisource':['wikisource'],'wikiversity':['wikiversity'],'wikivoyage':['wikivoyage'],'scratch':['scratch'],'v2ex':['v2ex'],'bbc':['bbc'],'archive':['internet archive'],'twitch':['twitch'],'discord':['discord'],'dropbox':['dropbox'],'docker':['docker'],'google':['google'],'nytimes':['new york times'],'quora':['quora'],'imgur':['imgur'],'reddit':['reddit'],'mega':['mega'],'pinterest':['pinterest'],'gravatar':['gravatar'],'bandcamp':['bandcamp'],'artstation':['artstation'],'deviantart':['deviantart'],'greasyfork':['greasy fork'],'fanbox':['fanbox'],'fandom':['fandom'],'nicovideo':['ニコニコ','niconico'],'mastodon':['mastodon'],'openwrt':['openwrt'],'shields':['shields'],'nexusmods':['nexus mods'],'amazon':['amazon'],'duckduckgo':['duckduckgo'],'wixmp':['wix'],'vimeo':['vimeo'],'vercel':['vercel'],'fdroid':['f-droid']}
 for key,vals in mapping.items():
  if key in host:brands+=vals
 if not brands:brands=[host.split('.')[-2]]
 valid=bool(title) and any(b in title.lower() for b in brands)
 if host=='dashboard.twitch.tv' and title=='Creator Dashboard' and '<html' in sl and 'twitch' in sl:valid=True;title+=' [Twitch metadata; public shell only, no authenticated dashboard verification]'
 if not valid and host in ['steamcommunity.com','www.pixiv.net','scratch.mit.edu','github.com']:valid=any(b in sl for b in brands) and '<html' in sl
 if not valid and host=='gist.github.com' and r['path']=='/discover':valid='GitHub' in h.get('semantic_markers',[]) and '<html' in sl;title=title or '[GitHub marker in bounded body; /discover endpoint]'
 if re.search(r'(domain.*sale|buy this domain|domain parking|domain is parked|coming soon)',title,re.I):valid=False
 return valid,'HTML title/brand: '+title[:200]+'; does not validate whole site'
def cert_ok(r):return r['certificate_validation'].get('chain') is True and r['certificate_validation'].get('original_hostname') is True and not r['insecure_probe']
def verified3(xs,predicate):
 return len({x['round'] for x in xs if predicate(x)})>=3
egress={'proxy':False,'addresses':[],'source':'raw/egress.jsonl'}
if (P/'raw/egress.jsonl').exists():
 for line in (P/'raw/egress.jsonl').read_text().splitlines():
  d=json.loads(line);kv=dict(z.split('=',1) for z in d.get('http',{}).get('sample','').splitlines() if '=' in z)
  if kv.get('ip') and d['certificate_validation'].get('chain') and d['certificate_validation'].get('original_hostname'):egress['addresses'].append({'family':d['family'],'ip':kv['ip'],'country':kv.get('loc'),'authenticated':True})
cs=read('candidates.json');rs=loadrows();results=[];bypass=[];exceptions=[];directomit=[];directreplace={};unresolved=[];conditionals=[]
resolved={x['hostname']:x for x in read('resolved_candidates.json')} if (P/'resolved_candidates.json').exists() else {}
dns_by_name={}
if (P/'raw/dns.jsonl').exists():
 for i,line in enumerate((P/'raw/dns.jsonl').read_text().splitlines(),1):
  d=json.loads(line);dns_by_name.setdefault(d.get('query_name'),[]).append({'query_type':d.get('query_type'),'authenticated':d.get('authenticated'),'rcode':d.get('dns',{}).get('Status'),'answers':d.get('dns',{}).get('Answer',[]),'error':d.get('error'),'evidence_ref':f'raw/dns.jsonl:{i}'})
for host,d in resolved.items():d['query_evidence']=dns_by_name.get(host,[])
for c in cs:
 h=c['hostname'];obs=[x for x in rs if x['hostname']==h];groups={}
 for x in obs:
  cap=65536 if x.get('experiment')=='content_validation_followup_180s' else 32768
  if 'http' in x:
   x['http']['hash_scope']='captured response body / decoded prefix, not assumed full object'
   if x.get('wire_bytes_read',x['http'].get('bytes_read',0))>=cap or x.get('body_read_error') or x['http'].get('bytes_read',0)>=262144:x['http']['body_truncated_possible']=True
  ok,reason=content(x,c);x['http_validation']={'application_usable':ok,'reason':reason};x['standard_https_success']=ok and cert_ok(x)
  groups.setdefault((x['ip'],x['path'],'same_ip_same_request_aggregate'),[]).append(x)
  cv=x['certificate_validation']
  if cv.get('original_hostname') is False or cv.get('chain') is False or x.get('strict_probe_error'):
   exceptions.append({'hostname':h,'ip':x['ip'],'mode':x['mode'],'sni':x['sni'],'error':x.get('strict_probe_error') or cv,'http_validation':x['http_validation'],'certificate':x.get('certificate'),'evidence_ref':x['evidence_ref'],'approved':False})
 endpoints=[];benefits=[];orig_native_good=False;orig_override_good=False;has_native_good=False
 for (ip,path,exp),xs in groups.items():
  modes={}
  for mode,sni in dict.fromkeys((x['mode'],x['sni']) for x in xs):
   ys=[x for x in xs if x['mode']==mode and x['sni']==sni];main=[x for x in ys if not x.get('diagnostic_retry')]
   good=verified3(main,lambda x:x['standard_https_success']);appgood=verified3(ys,lambda x:x['http_validation']['application_usable'])
   certbypass=verified3(ys,lambda x:x['http_validation']['application_usable'] and x['insecure_probe'] and (x['certificate_validation'].get('original_hostname') is False or bool(x.get('strict_probe_error'))))
   key=mode+(':'+sni if mode=='replace' else '');modes[key]={'sni':sni,'attempts':len(main),'strict_successes':sum(x['standard_https_success'] for x in main),'application_successes_including_insecure':sum(x['http_validation']['application_usable'] for x in ys),'strict_verified_3_rounds':good,'application_verified_3_rounds':appgood,'certificate_bypass_verified_3_rounds':certbypass,'evidence_refs':[x['evidence_ref'] for x in ys]}
   if certbypass:
    os=[x for x in xs if x['mode']=='original' and not x.get('diagnostic_retry')]
    ov=verified3(os,lambda x:x['standard_https_success']);original_transport_failed=bool(os) and verified3(os,lambda x: not x['tls_completed'] and x['tcp_established'])
    relevant=[x for x in ys if x['insecure_probe'] and x['http_validation']['application_usable']]
    bypass.append({'hostname':h,'mode':mode,'sni':sni,'ip':ip,'ip_origin':('doh_original' if any(x['ip_origin']=='doh_original' for x in xs) else xs[0]['ip_origin']),'listed_in_current_doh':ip in (resolved.get(h,{}).get('A',[])+resolved.get(h,{}).get('AAAA',[])),'path':path,'request_headers':relevant[0].get('extra_request_headers',{}),'rounds':sorted({x['round'] for x in relevant}),'strict_attempt_count':len(main),'successful_insecure_response_count':len(relevant),'observed_experiments':sorted({x.get('experiment','') for x in ys}),'certificate_errors':list({str(x.get('strict_probe_error') or x['certificate_validation']) for x in relevant}),'certificate_sha256':sorted({x['certificate']['sha256'] for x in relevant if 'certificate' in x}),'certificate_chain_valid':all(x['certificate_validation'].get('chain') is True for x in relevant),'original_sni_standard_already_works':ov,'observed_recovery_over_original_transport':original_transport_failed,'content_hashes':dict(collections.Counter(x['http']['sha256'] for x in relevant if x.get('http',{}).get('sha256'))),'evidence_refs':[x['evidence_ref'] for x in relevant],'approved_for_browser':False,'scope':'validated public resource only; ignoring certificate errors is NOT authenticated HTTPS'})
  a=modes.get('original',{});b=modes.get('omit',{});cc=[v for k,v in modes.items() if k.startswith('replace:') and v['strict_verified_3_rounds']]
  if a.get('strict_verified_3_rounds'):
   if xs[0]['ip_origin']=='doh_original':orig_native_good=True
   else:orig_override_good=True
  oa=[x for x in xs if x['mode']=='original' and not x.get('diagnostic_retry')]
  baseline_rst=verified3(oa,lambda x:not x['tls_completed'] and x['tcp_established'])
  if baseline_rst and (b.get('strict_verified_3_rounds') or cc):benefits.append((xs[0]['ip_origin'],b.get('strict_verified_3_rounds',False),cc))
  if xs[0]['ip_origin']=='doh_original' and any(v['strict_verified_3_rounds'] for v in modes.values()):has_native_good=True
  endpoints.append({'ip':ip,'family':xs[0]['family'],'ip_origin':xs[0]['ip_origin'],'path':path,'experiment':exp,'modes':modes,'observations':xs})
 hb=[x for x in bypass if x['hostname']==h]
 if orig_native_good:cl='normal';confidence='medium'
 elif benefits:
  pool=[x for x in benefits if x[0]=='doh_original'] or benefits
  b=any(x[1] for x in pool);cc=any(x[2] for x in pool)
  anyomit=any(x['mode']=='omit' and x['standard_https_success'] for x in obs)
  cl='both' if any(x[1] and x[2] for x in pool) else 'omit_sni' if b and not cc else 'replace_sni' if cc and not anyomit else 'inconclusive';confidence='medium'
 elif orig_override_good:cl='dns_or_ip_only';confidence='medium'
 elif len(obs)>=6 and all(not x['tcp_established'] for x in obs):cl='other_failure';confidence='medium'
 elif any(x.get('http',{}).get('status') in [401,403,421] for x in obs):cl='other_failure';confidence='medium'
 else:cl='inconclusive';confidence='low'
 # Certificate bypass is a separate capability, never a standard HTTPS classification.
 if hb and not orig_native_good:cl='inconclusive';confidence='medium';reason='application works in repeated insecure probes but certificate validation prevents standard HTTPS'
 else:reason='see endpoint-level TCP/TLS/certificate/HTTP outcomes'
 if not obs:reason='authenticated DoH returned no probeable public endpoint (or DNS failed); no fabricated endpoint used'
 reqip=bool((benefits or orig_override_good or hb) and not has_native_good and not any(x['ip_origin']=='doh_original' for x in hb))
 native_ips={e['ip'] for e in endpoints if e['ip_origin']=='doh_original'}
 omittested=bool(native_ips) and all(any(e['ip']==ip and e['modes'].get('omit',{}).get('strict_verified_3_rounds') for e in endpoints) for ip in native_ips)
 if cl in ['omit_sni','both'] and omittested:directomit.append(h)
 working=[{'ip':e['ip'],'mode':k,'sni':m['sni'],'ip_origin':e['ip_origin']} for e in endpoints for k,m in e['modes'].items() if m['strict_verified_3_rounds']]
 if cl in ['replace_sni','both']:
  for v in c.get('replacement_sni',[]):
   if native_ips and all(any(e['ip']==ip and e['modes'].get('replace:'+v,{}).get('strict_verified_3_rounds') for e in endpoints) for ip in native_ips):directreplace[h]={'sni':v,'also_supports_omit':omittested};break
 if reqip or (cl in ['omit_sni','both'] and not omittested):conditionals.append({'hostname':h,'classification':cl,'working_sni_values':working,'requires_ip_override':reqip})
 result={'hostname':h,'service':c.get('service'),'prior_source_only':c['prior_source_only'],'source_urls':c['source_urls'],'tested_at':{'start':min((x['tested_at'] for x in obs),default=None),'end':max(((datetime.datetime.fromisoformat(x['tested_at'])+datetime.timedelta(seconds=x['duration_s'])).isoformat() for x in obs),default=None)},'egress':egress,'dns':resolved.get(h),'endpoint_results':endpoints,'classification':cl,'confidence':confidence,'working_sni_values':working,'original_hostname_cert_validation':{'errors':sum(x['certificate_validation'].get('original_hostname') is False or bool(x.get('strict_probe_error')) for x in obs),'details':'per observation'},'http_validation':{'resource':c['path'],'strict_success_count':sum(x['standard_https_success'] for x in obs),'insecure_application_success_count':sum(x['insecure_probe'] and x['http_validation']['application_usable'] for x in obs)},'requires_ip_override':reqip,'ssl_bypass_verified':bool(hb),'notes':[reason,'Only selected public resource verified; redirects/errors/login/challenges not treated as recovery.','Shared-IP residual reset blocking is possible; original-SNI failures without established TCP do not establish SNI causality.','QUIC/HTTP3 not tested.']}
 results.append(result)
 if cl in ['inconclusive','other_failure'] or reqip:unresolved.append({'hostname':h,'reason':reason,'classification':cl,'notes':result['notes']})
write('results.json',results);write('ssl_bypass_verified.json',bypass);write('certificate_exception_candidates.json',exceptions);write('omit_sni_hosts.json',sorted(directomit));write('replace_sni_map.json',directreplace);write('ip_dependent_candidates.json',conditionals);write('unresolved.json',unresolved)
summary={'inventory_hosts':len(cs),'previously_untested_hosts':sum(c['prior_source_only'] for c in cs),'dns_attempted_hosts':len(resolved),'previously_untested_tcp_tls_hosts':sum(x['prior_source_only'] and bool(x['endpoint_results']) for x in results),'tcp_tls_tested_hosts':sum(bool(x['endpoint_results']) for x in results),'no_target_connection_hosts':[x['hostname'] for x in results if not x['endpoint_results']],'probes':len(rs),'classifications':dict(collections.Counter(x['classification'] for x in results)),'ssl_bypass_verified_hosts':sorted({x['hostname'] for x in bypass}),'ssl_bypass_recovery_over_original_hosts':sorted({x['hostname'] for x in bypass if x['observed_recovery_over_original_transport']}),'normal_but_omit_needs_cert_exception_hosts':sorted({x['hostname'] for x in bypass if x['original_sni_standard_already_works']}),'direct_omit_hosts':directomit,'direct_replace_map':directreplace}
write('summary.json',summary);print(json.dumps(summary,ensure_ascii=False,indent=2))
