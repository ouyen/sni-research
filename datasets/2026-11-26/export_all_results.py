"""Consolidated delivery: all 331 hosts, current HTTP criterion and full raw observations."""
import json,pathlib,csv,collections,datetime
P=pathlib.Path(__file__).resolve().parent
read=lambda n:json.loads((P/n).read_text())
base={r['hostname']:r for r in read('results.json')}
cap={r['hostname']:r for r in read('sni_capability_all_331.json')}
diff={r['hostname']:r for r in read('http_reachability_results.json')}
assert set(base)==set(cap)==set(diff) and len(base)==331
labels={'direct_omit_strict':'省略可用，所测原生IP均证书通过','direct_omit_with_certificate_exception':'省略可用，所测原生IP需证书例外','omit_ip_conditional':'省略可用，有IP或证书条件','replacement_verified_omission_not_verified':'替换已验证，省略未验证成功','intermittent_only':'调整仅间歇成功，未达三轮','no_adjusted_http_observed':'已测调整未取得HTTP响应','no_public_endpoint':'无可测公网地址'}
rows=[];flat=[]
for h in sorted(base):
 b,c,d=base[h],cap[h],diff[h]
 eps=[]
 for e in c['endpoint_results']:
  original=next(z for z in b['endpoint_results'] if z['ip']==e['ip'] and z['path']==e['path'])
  differential=next(z for z in d['endpoint_results'] if z['ip']==e['ip'] and z['path']==e['path'])
  eps.append({**e,'sni_difference':differential,'observations':original['observations']})
 candidate_sni=sorted({m['sni'] for e in eps for m in e['modes'] if m['mode']=='replace'})
 working_sni=sorted({z['sni'] for z in c['replacement_proofs']})
 row={'hostname':h,'service':b['service'],'classification':c['capability_classification'],'classification_zh':labels[c['capability_classification']],'success_criterion':'any valid HTTP status 100-599; 3 distinct rounds on same IP/path/mode; application content not required','tested_at':b['tested_at'],'egress':b['egress'],'source_urls':b['source_urls'],'dns':b['dns'],'dns_pollution':'未判定：没有运营商DNS对照','original_sni_http_observed':c['original_sni_http_observed'],'confirmed_sni_sensitive_difference':bool(d['confirmed_endpoint_proofs']),'differential_classification':d['classification'],'original_failure_vs_adjusted_success_proofs':d['confirmed_endpoint_proofs'],'native_tested_ips':c['native_tested_ips'],'omit_verified_ips':c['omit_verified_ips'],'omit_strict_verified_ips':c['omit_strict_verified_ips'],'omit_unverified_native_ips':c['omit_unverified_native_ips'],'omit_strict_unverified_native_ips':c['omit_strict_unverified_native_ips'],'tested_replacement_sni_values':candidate_sni,'working_replacement_sni_values':working_sni,'replacement_proofs':c['replacement_proofs'],'replacement_necessary_in_tested_modes_on_this_egress':d['replacement_necessary_in_tested_modes'],'certificate_exception_approved':False,'endpoint_results':eps,'legacy_application_content_classification':b['classification'],'notes':['Original SNI working does not exclude omission/replacement capability.','Certificate exceptions and IP conditions are endpoint-specific.','Compatibility on this egress does not prove bypass on other networks.','QUIC/HTTP3 not tested.']}
 rows.append(row)
 observations=[o for e in eps for o in e['observations']]
 errors=sorted({str(o.get('strict_probe_error') or o['certificate_validation']) for o in observations if o.get('http',{}).get('status') and o['insecure_probe']})
 mode_summary=[]
 for e in eps:
  for m in e['modes']:
   mode_summary.append(f"{e['ip']} {e['path']} {m['mode']} SNI={m['sni']} HTTP轮次={m['http_success_rounds']} 证书通过轮次={m['strict_success_rounds']} HTTP状态={m['http_status_counts']}")
 flat.append({'hostname':h,'service':b['service'],'classification':row['classification_zh'],'原始SNI曾收到HTTP':c['original_sni_http_observed'],'同IP已证实SNI敏感差异':row['confirmed_sni_sensitive_difference'],'原生目标IP':'; '.join(c['native_tested_ips']),'省略三轮通过IP':'; '.join(c['omit_verified_ips']),'省略证书通过IP':'; '.join(c['omit_strict_verified_ips']),'省略未验证原生IP':'; '.join(c['omit_unverified_native_ips']),'已测替代SNI':'; '.join(candidate_sni),'三轮有效替代SNI':'; '.join(working_sni),'本出口已测仅替换有效':row['replacement_necessary_in_tested_modes_on_this_egress'],'DNS污染':'未判定','逐IP模式结果':'\n'.join(mode_summary),'取得HTTP时证书错误':'\n'.join(errors),'来源URL':'\n'.join(b['source_urls'])})
(P/'all_results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
with (P/'all_results.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(flat[0]));w.writeheader();w.writerows(flat)
counts=collections.Counter(r['classification'] for r in rows)
summary={'generated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'total_hosts':len(rows),'criterion':'any HTTP status; repeated same-IP comparisons; original SNI success does not exclude capability','classifications':dict(counts),'confirmed_sni_sensitive_difference_hosts':sum(r['confirmed_sni_sensitive_difference'] for r in rows),'records_with_target_connections':sum(bool(r['endpoint_results']) for r in rows),'raw_probe_records':sum(len(e['observations']) for r in rows for e in r['endpoint_results'])}
(P/'all_results_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
text='# 全部331个主机：统一总结果\n\n最新版统一交付。JSON包含全部逐连接证据；CSV适合筛选、搜索；本页为逐域名索引。成功按任意有效HTTP响应判断，不要求200。原始SNI正常也纳入调整能力验证。\n\n## 统计\n\n|结果|数量|\n|---|---:|\n'
for cl,n in counts.items():text+=f'|{labels[cl]}|{n}|\n'
text+='\n## 全部主机\n\n|序号|主机|调整能力|原始SNI有HTTP|已证实同IP差异|有效替代SNI|\n|---:|---|---|---|---|---|\n'
for i,r in enumerate(rows,1):text+=f"|{i}|{r['hostname']}|{r['classification_zh']}|{'是' if r['original_sni_http_observed'] else '否'}|{'是' if r['confirmed_sni_sensitive_difference'] else '否'}|{', '.join(r['working_replacement_sni_values'])}|\n"
text+='\nIP选择和证书要求必须查看JSON/CSV逐端点条件。替代值出现于表中仅说明某个IP已验证，不代表所有解析地址可用。DNS污染没有运营商DNS对照，全部保持未判定。未测试QUIC；其他出口效果不能由本出口保证。\n'
(P/'all_results.md').write_text(text)
assert len(rows)==331 and len({r['hostname'] for r in rows})==331
assert summary['raw_probe_records']==5107
with (P/'all_results.csv').open(encoding='utf-8-sig') as f:assert len(list(csv.DictReader(f)))==331
print(json.dumps(summary,ensure_ascii=False,indent=2))
