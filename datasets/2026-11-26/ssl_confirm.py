"""Focused certificate-error verification; same Host/IP/path, A last, 180s between rounds."""
import probe,time,concurrent.futures,ssl_confirm_config

def work(c):
 for n in range(1,4):
  modes=[('omit',None)]+[('replace',s) for s in c.get('replacement_sni',[])]+[('original',c['hostname'])]
  for mode,sni in modes:
   r=probe.request(c['hostname'],c['ip'],sni,c['path'],cap=32768);r.pop('_body',None);r.update(mode=mode,round=n,ip_origin=c['ip_origin'],experiment='ssl_focus_180s_A_last');probe.log('confirm.jsonl',r);print(n,c['hostname'],mode,r.get('http',{}).get('status'),r['certificate_validation'],r.get('error'),flush=True);time.sleep(2)
  if n<3:time.sleep(180)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(work,ssl_confirm_config.TARGETS))
(probe.ROOT/'ssl_focus_done').write_text(probe.now())
