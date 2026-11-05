import json
out={}
def safe(fn,d='ERR'):
    try: return fn()
    except Exception as e: return d+':'+repr(e)[:40]
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
sc=op('/project1/zz_speed_ctrl')
out['zz_speed_ctrl_type']=safe(lambda: sc.type if sc else 'MISSING')
out['zz_speed_ctrl_chans']=safe(lambda: [(c.name,round(c.eval(),3)) for c in sc.chans()] if sc else [])
out['zz_speed_ctrl_pars']=safe(lambda: [p.name for p in sc.pars() if 'val' in p.name.lower() or 'name' in p.name.lower() or 'const' in p.name.lower()][:8] if sc else [])
adi=op('/project1/zz_spotify_in'); zo=op('/project1/zz_audioout')
out['in_warn']=safe(lambda: adi.warnings()[:50])
out['out_warn']=safe(lambda: zo.warnings()[:50])
out['in_rms']=rms('/project1/zz_spotify_in')
out['vs_rms']=rms('/project1/zz_vs')
out['vs_chans']=safe(lambda: op('/project1/zz_vs').numChans)
out['freq_expr']=safe(lambda: op('/project1/zz_filter').par.cutofffrequency.expr[:70])
out['vol_expr']=safe(lambda: zo.par.volume.expr[:60])
out['gesture_active']=safe(lambda: str(op('/project1/zz_gesture_exec').par.active.eval()))
out['mode']=safe(lambda: op('/project1/zz_mode')['mode'].eval())
print('VA2'+json.dumps(out))
