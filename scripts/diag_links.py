import json
def rms(p):
    o=op(p)
    if not o: return 'MISSING'
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)[:40]
out={}
zt=op('/project1/zz_audiotest')
out['zt_play']=str(zt.par.play.eval()); out['zt_rms']=rms('/project1/zz_audiotest')
out['zt_chans']=zt.numChans; out['zt_rate']=zt.rate
tmp=op('/project1/zz_tmp_out')
out['tmp_active']=str(tmp.par.active.eval()); out['tmp_device']=tmp.par.device.eval()
out['tmp_errors']=[str(e)[:70] for e in (tmp.errors(recurse=False) if hasattr(tmp,'errors') else [])][:3]
out['tmp_warnings']=[str(w)[:70] for w in (tmp.warnings(recurse=False) if hasattr(tmp,'warnings') else [])][:3]
adi=op('/project1/zz_spotify_in')
out['adi_device']=adi.par.device.eval(); out['adi_rate']=adi.rate; out['adi_chans']=adi.numChans
out['adi_errors']=[str(e)[:70] for e in (adi.errors(recurse=False) if hasattr(adi,'errors') else [])][:3]
out['adi_warnings']=[str(w)[:70] for w in (adi.warnings(recurse=False) if hasattr(adi,'warnings') else [])][:3]
# params relevantes do audiodevin
for pn in ['driver','format','rate','samplerate','bufferlength','active']:
    if hasattr(adi.par,pn):
        try: out['adi_'+pn]=str(adi.par[pn].eval())
        except Exception: pass
print('DL'+json.dumps(out))
