import json,pathlib,collections,ssl,hashlib
P=pathlib.Path(__file__).resolve().parent
rows=[]
for f in ['probes.jsonl','confirm.jsonl']:
 if (P/'raw'/f).exists():
  for i,l in enumerate((P/'raw'/f).read_text().splitlines(),1):rows.append((f,i,json.loads(l)))
counts=collections.Counter((r['hostname'],r['ip'],r['path'],r['mode'],r['sni'],r.get('experiment')) for f,i,r in rows if not r.get('diagnostic_retry'))
combined=collections.Counter()
for k,n in counts.items():combined[k[:-1]]+=n
inc=[{'group':k,'count':n} for k,n in combined.items() if n<3];checks=0
for f,i,r in rows:
 if 'actual_clienthello_hex' in r:
  b=bytes.fromhex(r['actual_clienthello_hex']);assert b[0]==1;p=4+2+32;p+=1+b[p];p+=2+int.from_bytes(b[p:p+2],'big');p+=1+b[p];end=p+2+int.from_bytes(b[p:p+2],'big');p+=2;names=[];ext=[]
  while p<end:
   t=int.from_bytes(b[p:p+2],'big');n=int.from_bytes(b[p+2:p+4],'big');v=b[p+4:p+4+n];ext.append(t)
   if t==0:names.append(v[5:].decode())
   p+=4+n
  assert (0 not in ext and not names) if r['sni'] is None else names==[r['sni']],(f,i,names,r['sni']);checks+=1
 if r.get('certificate'):
  c=r['certificate'];assert hashlib.sha256(ssl.PEM_cert_to_DER_cert((P/c['pem']).read_text())).hexdigest()==c['sha256']
for f in P.glob('*.json'):json.loads(f.read_text())
cs=json.loads((P/'candidates.json').read_text());resolved=json.loads((P/'resolved_candidates.json').read_text());assert {c['hostname'] for c in cs}=={c['hostname'] for c in resolved}
es=json.loads((P/'endpoints.json').read_text());missing=[]
for e in es:
 for mode,sni in [('original',e['hostname']),('omit',None)]+[('replace',v) for v in e['replacement_sni']]:
  k=(e['hostname'],e['ip'],e['path'],mode,sni,'expanded_screen')
  if counts[k]<3:missing.append({'group':k,'count':counts[k]})
v={'candidate_count':len(cs),'all_candidates_dns_attempted':True,'raw_probe_count':len(rows),'actual_clienthello_assertions_passed':checks,'certificate_fingerprints_verified':True,'incomplete_groups':inc,'missing_planned_groups':missing,'main_plan_complete':not inc and not missing,'pending_supplemental_content':not (P/'content_done').exists(),'complete':not inc and not missing and (P/'content_done').exists()}
(P/'validation.json').write_text(json.dumps(v,ensure_ascii=False,indent=2));print({k:v for k,v in v.items() if k not in ['incomplete_groups','missing_planned_groups']},'incomplete',len(inc),'missing',len(missing))
