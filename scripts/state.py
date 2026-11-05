import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
out={}
out['rms_spotify_in']=rms('/project1/zz_spotify_in')
out['lpf_ctrl']=round(op('/project1/zz_lpf_ctrl')['chan1'].eval(),1) if op('/project1/zz_lpf_ctrl') else 'MISSING'
out['vol_ctrl']=round(op('/project1/zz_vol_ctrl')['chan1'].eval(),3) if op('/project1/zz_vol_ctrl') else 'MISSING'
out['lpf_applied']=round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
out['kb_active']=str(op('/project1/zz_keys').par.active.eval()) if op('/project1/zz_keys') else 'MISSING'
print('ST'+json.dumps(out))
