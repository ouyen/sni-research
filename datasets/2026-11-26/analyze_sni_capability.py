"""SNI omission/replacement compatibility, independent of whether original SNI currently works."""
import pathlib,json,collections,csv
P=pathlib.Path(__file__).resolve().parent
read=lambda f:json.loads((P/f).read_text())
def write(f,v): (P/f).write_text(json.dumps(v,ensure_ascii=False,indent=2))
def http(x):return isinstance(x.get('http',{}).get('status'),int) and 100<=x['http']['status']<=599
def strict(x):return http(x) and not x['insecure_probe'] and x['certificate_validation'].get('chain') is True and x['certificate_validation'].get('original_hostname') is True
focus={x['hostname'] for x in read('http_reachability_results.json') if x['classification']=='original_http_reachable'}
old={x['hostname']:x for x in read('http_reachability_results.json')};allrows=[];verified=0
for r in read('results.json'):
 endpoints=[];native={e['ip'] for e in r['endpoint_results'] if e['ip_origin']=='doh_original'};om=set();os=set();reps=[];has_partial=False
 for e in r['endpoint_results']:
  modes=[]
  for mode,sni in dict.fromkeys((o['mode'],o['sni']) for o in e['observations']):
   oo=[o for o in e['observations'] if o['mode']==mode and o['sni']==sni];main=[o for o in oo if not o.get('diagnostic_retry')];hr={o['round'] for o in oo if http(o)};sr={o['round'] for o in oo if strict(o)}
   assert len({o['round'] for o in main})>=3,(r['hostname'],e['ip'],mode,sni)
   if mode!='original':verified+=1
   m={'mode':mode,'sni':sni,'attempted_rounds':sorted({o['round'] for o in main}),'http_success_rounds':sorted(hr),'strict_success_rounds':sorted(sr),'verified_http_3_rounds':len(hr)>=3,'verified_strict_3_rounds':len(sr)>=3,'requires_certificate_exception_for_verified_success':len(hr)>=3 and len(sr)<3,'http_status_counts':dict(collections.Counter(str(o['http']['status']) for o in oo if http(o))),'errors':dict(collections.Counter(o.get('error','') for o in oo if o.get('error'))),'certificate_errors':[{'validation':o['certificate_validation'],'strict_error':o.get('strict_probe_error'),'certificate_sha256':o.get('certificate',{}).get('sha256'),'evidence_ref':o['evidence_ref']} for o in oo if http(o) and o['insecure_probe']],'evidence_refs':[o['evidence_ref'] for o in oo]}
   modes.append(m)
   if mode=='omit' and len(hr)>=3:om.add(e['ip'])
   if mode=='omit' and len(sr)>=3:os.add(e['ip'])
   if mode=='replace' and len(hr)>=3:reps.append({'ip':e['ip'],'ip_origin':e['ip_origin'],'path':e['path'],**m})
   if mode!='original' and hr:has_partial=True
  endpoints.append({'ip':e['ip'],'ip_origin':e['ip_origin'],'path':e['path'],'modes':modes})
 if native and native<=os:cl='direct_omit_strict'
 elif native and native<=om:cl='direct_omit_with_certificate_exception'
 elif om:cl='omit_ip_conditional'
 elif reps:cl='replacement_verified_omission_not_verified'
 elif has_partial:cl='intermittent_only'
 elif not endpoints:cl='no_public_endpoint'
 else:cl='no_adjusted_http_observed'
 allrows.append({'hostname':r['hostname'],'tested_at':r['tested_at'],'egress':r['egress'],'certificate_exception_approved':False,'in_previously_normal_122':r['hostname'] in focus,'capability_classification':cl,'original_sni_http_observed':old[r['hostname']]['original_http_observed_any_endpoint'],'omission_ever_returned_http':any(m['http_success_rounds'] for e in endpoints for m in e['modes'] if m['mode']=='omit'),'native_tested_ips':sorted(native),'omit_verified_ips':sorted(om),'omit_strict_verified_ips':sorted(os),'omit_unverified_native_ips':sorted(native-om),'omit_strict_unverified_native_ips':sorted(native-os),'replacement_proofs':reps,'endpoint_results':endpoints,'source_urls':r['source_urls'],'evidence_scope':'this egress only; compatibility does not prove bypass on another network'})
fr=[r for r in allrows if r['in_previously_normal_122']];assert len(fr)==122
write('sni_capability_all_331.json',allrows);write('normal_122_sni_capability.json',fr)
for prefix,rr in [('capability',allrows),('normal_122',fr)]:
 write(prefix+'_omit_sni_hosts.json',[r['hostname'] for r in rr if r['capability_classification']=='direct_omit_strict'])
 write(prefix+'_certificate_exception_candidates.json',[r for r in rr if r['capability_classification']=='direct_omit_with_certificate_exception'])
 write(prefix+'_conditional_hosts.json',[r for r in rr if r['capability_classification'] in ['omit_ip_conditional','replacement_verified_omission_not_verified']])
 rm={}
 for r in rr:
  if r['replacement_proofs']:
   values=sorted({z['sni'] for z in r['replacement_proofs']});rm[r['hostname']]={'omission_verified':bool(r['omit_verified_ips']),'original_sni_http_observed':r['original_sni_http_observed'],'alternatives':[{'sni':sni,'all_sampled_native_ips_verified':bool(r['native_tested_ips']) and set(r['native_tested_ips'])<={z['ip'] for z in r['replacement_proofs'] if z['sni']==sni},'evidence':[z for z in r['replacement_proofs'] if z['sni']==sni]} for sni in values]}
 write(prefix+'_replace_sni_map.json',rm)
summary={'focus_hosts':122,'focus_classifications':dict(collections.Counter(r['capability_classification'] for r in fr)),'focus_omit_any_ip':sum(bool(r['omit_verified_ips']) for r in fr),'focus_omit_strict_any_ip':sum(bool(r['omit_strict_verified_ips']) for r in fr),'all_hosts':331,'all_classifications':dict(collections.Counter(r['capability_classification'] for r in allrows)),'all_planned_endpoint_modes_have_at_least_three_rounds':True,'checked_non_original_endpoint_modes':verified,'new_network_tests':False};write('sni_capability_summary.json',summary)
labels={'direct_omit_strict':'所有采样原生IP省略可用，证书通过','direct_omit_with_certificate_exception':'所有采样原生IP省略可用，需证书例外','omit_ip_conditional':'省略可用，但有IP或证书条件','replacement_verified_omission_not_verified':'替换已验证，省略未验证成功','intermittent_only':'只有间歇性成功，未达三轮','no_adjusted_http_observed':'调整模式没有取得HTTP','no_public_endpoint':'无可测公网地址'}
text='# 原始SNI可达的122个主机：省略/替换能力验证\n\n本表不再要求原始SNI失败。301/403/404等有效HTTP响应均计连接成功。复核已存在的三轮对照，不新增网络请求；每个目标IP和已安排SNI模式均有至少三轮记录，无漏测组。没有已知替代SNI的主机只验证省略，不随意编造替代值。\n\n本出口兼容省略/替换，不等于已证明其他出口也能绕过；其他出口可能另有DNS/IP/QUIC问题。证书例外候选不等于批准放行全部SSL错误。IPv4/IPv6分开，只有所有采样原生地址都通过的省略能力才进入直接名单。\n\n'
for cl,label in labels.items():
 rr=[r for r in fr if r['capability_classification']==cl]
 if not rr:continue
 text+=f'## {label}：{len(rr)}个\n\n'
 for r in rr:
  text+='- `'+r['hostname']+'`'
  if cl=='omit_ip_conditional':text+='；已验证省略IP：'+', '.join(r['omit_verified_ips'])+'；未验证原生IP：'+(', '.join(r['omit_unverified_native_ips']) or '无/见证书条件')
  if cl=='replacement_verified_omission_not_verified':text+='；'+', '.join(z['sni']+' @ '+z['ip'] for z in r['replacement_proofs'])
  text+='\n'
 text+='\n'
text+='## 文件说明\n\nnormal_122_sni_capability.json及CSV涵盖本组全部122个；normal_122_omit_sni_hosts.json为52个无需证书例外的直接省略名单。normal_122_certificate_exception_candidates.json保存32个证书条件及错误。normal_122_conditional_hosts.json保存逐IP条件。\n\ncapability_omit_sni_hosts.json等capability前缀文件涵盖全部331个，不再因原始SNI正常而排除。旧http_omit_sni_hosts.json是“本出口有必要绕过”的名单，两者语义不同。\n'
(P/'normal_122_report.md').write_text(text)
with (P/'normal_122_sni_capability.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['hostname','能力分类','已验证省略IP','证书有效省略IP','未验证省略的原生IP','有效替代SNI'])
 for r in fr:w.writerow([r['hostname'],labels[r['capability_classification']],';'.join(r['omit_verified_ips']),';'.join(r['omit_strict_verified_ips']),';'.join(r['omit_unverified_native_ips']),';'.join(sorted({x['sni'] for x in r['replacement_proofs']}))])
print(json.dumps(summary,ensure_ascii=False,indent=2))
