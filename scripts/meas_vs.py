import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
print('MV'+json.dumps({'in':rms('/project1/zz_spotify_in'),'vs':rms('/project1/zz_vs'),'lpf':rms('/project1/zz_filter')}))
