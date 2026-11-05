import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)
zo=op('/project1/zz_audioout')
out={'zz_audioout_active':str(zo.par.active.eval()),
     'zz_audioout_vol':round(zo.par.volume.eval(),3),
     'rms_into_out':rms('/project1/zz_filter'),
     'zz_audioout_recv':rms('/project1/zz_audioout')}
print('CHK'+json.dumps(out))
