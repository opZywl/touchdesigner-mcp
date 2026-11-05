import json
def rms(p):
    o=op(p)
    if not o: return 'MISSING'
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)[:40]
out={}
adi=op('/project1/zz_spotify_in')
out['in_device']=adi.par.device.eval()
out['in_active']=str(adi.par.active.eval()) if hasattr(adi.par,'active') else '?'
out['in_numchans']=adi.numChans
out['in_numsamples']=adi.numSamples
out['rms_in']=rms('/project1/zz_spotify_in')
out['rms_hpf']=rms('/project1/zz_hpf')
out['rms_lpf']=rms('/project1/zz_filter')
out['rms_out']=rms('/project1/zz_audioout')
zo=op('/project1/zz_audioout')
out['out_device']=zo.par.device.eval()
out['out_active']=str(zo.par.active.eval())
out['out_vol']=round(zo.par.volume.eval(),3)
out['in_errors']=[str(e)[:70] for e in (adi.errors(recurse=False) if hasattr(adi,'errors') else [])][:3]
print('DS'+json.dumps(out))
