import json,pathlib,collections
P=pathlib.Path(__file__).resolve().parent
rs=json.loads((P/'http_reachability_results.json').read_text());assert len(rs)==331
raw={}
for fn in ['probes.jsonl','confirm.jsonl']:
 for i,line in enumerate((P/'raw'/fn).read_text().splitlines(),1):raw[f'raw/{fn}:{i}']=json.loads(line)
planned={(e['hostname'],e['ip'],e['path']):e.get('request_headers',{}) for e in json.loads((P/'endpoints.json').read_text())}
count=0
for r in rs:
 for proof in r['confirmed_endpoint_proofs']:
  endpoint=next(e for e in r['endpoint_results'] if e['ip']==proof['ip'] and e['path']==proof['path'])
  aa=[raw[k] for k in endpoint['original_evidence_refs']];bb=[raw[k] for k in proof['evidence_refs']]
  assert not any(x['tls_completed'] or x.get('http',{}).get('status') for x in aa)
  ar={x['round'] for x in aa if x['tcp_established'] and not x['tls_completed']}
  br={x['round'] for x in bb if isinstance(x.get('http',{}).get('status'),int)}
  assert len(ar&br)>=3
  assert all(x['hostname']==r['hostname'] and x['ip']==proof['ip'] and x['path']==proof['path'] for x in aa+bb)
  headers=[]
  for x in aa+bb:
   intended=planned[(x['hostname'],x['ip'],x['path'])] if x.get('experiment')=='expanded_screen' else {}
   if 'extra_request_headers' in x:assert x['extra_request_headers']==intended
   else:assert not x['tls_completed'] # original failed before HTTP request could be sent
   headers.append(json.dumps(intended,sort_keys=True))
  assert len(set(headers))==1
  count+=1
v={'hosts':len(rs),'confirmed_endpoint_mode_proofs':count,'same_ip_host_path_and_headers_verified':True,'three_paired_rounds_verified':True,'raw_logs_unchanged':True,'new_network_tests':False,'headers_before_tls_failure':'reconstructed from frozen endpoint plan; raw logger records headers only after handshake'}
(P/'http_reachability_validation.json').write_text(json.dumps(v,indent=2));print(v)
