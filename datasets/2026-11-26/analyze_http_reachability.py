"""User's revised success criterion: valid HTTP status, any code; original SNI must fail on same endpoint."""
import json,pathlib,collections,csv
P=pathlib.Path(__file__).resolve().parent
read=lambda f:json.loads((P/f).read_text())
write=lambda f,v:(P/f).write_text(json.dumps(v,ensure_ascii=False,indent=2))
def http(o):return isinstance(o.get('http',{}).get('status'),int) and 100<=o['http']['status']<=599
def secure(o):return http(o) and not o['insecure_probe'] and o['certificate_validation'].get('chain') is True and o['certificate_validation'].get('original_hostname') is True
def rounds(xs,pred):return {x['round'] for x in xs if pred(x)}
allr=[];direct=[];certdirect=[];replmap={};conditional=[]
for r in read('results.json'):
 eps=[];proofs=[];weak=[];orig_any=False;native_orig_any=False;native_ips=set();omit_http_ips=set();omit_secure_ips=set()
 for e in r['endpoint_results']:
  xs=e['observations'];a=[x for x in xs if x['mode']=='original'];am=[x for x in a if not x.get('diagnostic_retry')]
  orig_any|=any(http(x) for x in a)
  if e['ip_origin']=='doh_original':
   native_ips.add(e['ip']);native_orig_any|=any(http(x) for x in a)
  ar=rounds(am,lambda x: x['tcp_established'] and not x['tls_completed'])
  strong_base=len(rounds(am,lambda x:True))>=3 and not any(http(x) or x['tls_completed'] for x in a)
  modes=[]
  for mode,sni in dict.fromkeys((x['mode'],x['sni']) for x in xs):
   yy=[x for x in xs if x['mode']==mode and x['sni']==sni];hr=rounds(yy,http);sr=rounds(yy,secure);cr=rounds(yy,lambda x:http(x) and x['insecure_probe'])
   paired=sorted(hr&ar);strictpaired=sorted(sr&ar)
   confirmed=mode!='original' and strong_base and len(paired)>=3
   m={'mode':mode,'sni':sni,'http_rounds':sorted(hr),'strict_https_rounds':sorted(sr),'insecure_http_rounds':sorted(cr),'http_status_counts':dict(collections.Counter(str(x['http']['status']) for x in yy if http(x))),'confirmed_same_ip_sni_difference':confirmed,'paired_success_original_tls_failure_rounds':paired,'certificate_exception_needed_for_verified_rounds':confirmed and len(strictpaired)<3,'certificate_errors':list(dict.fromkeys(str(x.get('strict_probe_error') or x['certificate_validation']) for x in yy if http(x) and x['insecure_probe'])),'evidence_refs':[x['evidence_ref'] for x in yy]}
   modes.append(m)
   if mode=='omit' and len(hr)>=3:omit_http_ips.add(e['ip'])
   if mode=='omit' and len(sr)>=3:omit_secure_ips.add(e['ip'])
   if confirmed:proofs.append(dict(m,ip=e['ip'],path=e['path'],ip_origin=e['ip_origin']))
   elif mode!='original' and hr and not any(http(x) for x in a):weak.append(dict(m,ip=e['ip'],path=e['path'],reason='original mode has no HTTP, but fewer than three paired rounds or TCP-stage/other baseline uncertainty'))
  eps.append({'ip':e['ip'],'ip_origin':e['ip_origin'],'path':e['path'],'original_http_rounds':sorted(rounds(a,http)),'original_tcp_established_tls_failure_rounds':sorted(ar),'original_evidence_refs':[x['evidence_ref'] for x in a],'modes':modes})
 omit=[x for x in proofs if x['mode']=='omit'];rep=[x for x in proofs if x['mode']=='replace']
 if proofs:cl='both' if omit and rep else 'omit_sni' if omit else 'replace_sni'
 elif weak:cl='intermittent_or_insufficient_control'
 elif orig_any:cl='original_http_reachable'
 elif not eps:cl='no_public_endpoint'
 else:cl='no_verified_bypass'
 # Replacement-only is asserted only when omission also actually failed, not merely fell short of three rounds.
 replacement_necessary=bool(rep) and not omit and all(not any(m['http_rounds'] for m in e['modes'] if m['mode']=='omit') for e in eps)
 if cl=='replace_sni' and not replacement_necessary:cl='replace_verified_omit_inconclusive'
 rr={'hostname':r['hostname'],'classification':cl,'criterion':'any valid HTTP status; not full application usability','dns_pollution':'not determined','original_http_observed_any_endpoint':orig_any,'original_http_observed_native_endpoint':native_orig_any,'confirmed_endpoint_proofs':proofs,'partial_evidence':weak,'endpoint_results':eps,'replacement_necessary_in_tested_modes':replacement_necessary,'native_ips':sorted(native_ips),'omit_http_unverified_native_ips':sorted(native_ips-omit_http_ips),'omit_secure_unverified_native_ips':sorted(native_ips-omit_secure_ips),'source_urls':r['source_urls']}
 allr.append(rr)
 if omit and native_ips and native_ips<=omit_secure_ips and not native_orig_any:direct.append(r['hostname'])
 elif omit and native_ips and native_ips<=omit_http_ips and not native_orig_any:certdirect.append({'hostname':r['hostname'],'certificate_errors':list(dict.fromkeys(z for x in omit for z in x['certificate_errors'])),'requires_omit_sni':True,'requires_ip_override':False,'approved':False,'evidence':omit})
 if proofs and r['hostname'] not in direct and not any(x['hostname']==r['hostname'] for x in certdirect):conditional.append(rr)
 if rep:
  replmap[r['hostname']]={'alternatives':sorted({x['sni'] for x in rep}),'also_supports_omit':bool(omit),'replacement_necessary_in_tested_modes':replacement_necessary,'original_http_observed_native_endpoint':native_orig_any,'evidence':rep}
write('http_reachability_results.json',allr);write('http_omit_sni_hosts.json',direct);write('http_omit_sni_certificate_candidates.json',certdirect);write('http_replace_sni_map.json',replmap);write('http_ip_or_baseline_conditional.json',conditional)
summary={'total_hosts':len(allr),'classifications':dict(collections.Counter(x['classification'] for x in allr)),'confirmed_sni_difference_hosts':sum(bool(x['confirmed_endpoint_proofs']) for x in allr),'direct_omit_without_certificate_exception':direct,'direct_omit_with_certificate_exception':[x['hostname'] for x in certdirect],'conditional_hosts':[x['hostname'] for x in conditional],'replacement_necessary_hosts':[x['hostname'] for x in allr if x['replacement_necessary_in_tested_modes']]};write('http_reachability_summary.json',summary)
with (P/'http_reachability_all_hosts.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['hostname','classification','原始SNI曾收到HTTP','省略无需证书例外直接候选','省略需要证书例外直接候选','仅替换有效','未验证省略的原生IP'])
 for x in allr:w.writerow([x['hostname'],x['classification'],x['original_http_observed_any_endpoint'],x['hostname'] in direct,any(z['hostname']==x['hostname'] for z in certdirect),x['replacement_necessary_in_tested_modes'],','.join(x['omit_http_unverified_native_ips'])])
text='# 按任意HTTP响应判断SNI绕过效果\n\n按用户新标准复核已有日志：100–599有效HTTP状态均算连接通过，包括3xx/4xx/5xx。原始Host、路径、IP不变。仍区分严格证书成功与诊断绕过。没有新增网络请求。\n\n确认条件：同一IP/路径至少3个对应轮次原始SNI在TCP建立后TLS失败，而省略/替换取得HTTP响应；该组原始模式没有任何TLS完成/HTTP成功记录。单纯TCP失败不归因SNI。证据仅支持SNI敏感差异/疑似干扰，不证明网络封锁归因。\n\n直接候选还要求所测原生DoH地址都验证了省略，且所有所测原生地址原始SNI均未收到HTTP。规则IP/部分IP成功及原始SNI在其他IP可用的项单列。\n\n'
text+='## 统计\n\n'+json.dumps(summary['classifications'],ensure_ascii=False,indent=2)+'\n\n'
for label,hosts in [('直接省略，证书通过',direct),('直接省略，另需证书例外',[x['hostname'] for x in certdirect]),('有IP条件或原始模式其他地址可用',[x['hostname'] for x in conditional]),('实测仅替换有效',summary['replacement_necessary_hosts'])]:text+=f'## {label}（{len(hosts)}）\n\n'+('\n'.join('- `'+h+'`' for h in hosts) or '无')+'\n\n'
text+='## 全331项\n\n|主机|连接标准分类|原始模式曾收到HTTP|已确认方式、IP和HTTP状态|\n|---|---|---|---|\n'
for x in allr:
 proof='; '.join(f"{z['mode']} {z['sni'] or '(无SNI)'} @ {z['ip']} HTTP {','.join(z['http_status_counts'])}" for z in x['confirmed_endpoint_proofs'])
 text+=f"|{x['hostname']}|{x['classification']}|{x['original_http_observed_any_endpoint']}|{proof}|\n"
text+='\n这套文件按连接标准判断，旧report.md及旧名单按应用内容标准判断，不能混用。证书候选不是自动批准的所有SSL错误放行名单。无QUIC测试。\n'
(P/'http_reachability_report.md').write_text(text)
print(json.dumps(summary,ensure_ascii=False,indent=2))
