import json
def safe(fn, d='?'):
    try: return fn()
    except Exception: return d

def rms(path):
    o = op(path)
    if not o: return None
    try:
        import numpy
        a = o.numpyArray()
        if a is None: return 0.0
        return round(float((a**2).mean()**0.5), 5)
    except Exception:
        try: return round(abs(o[0].eval()),5)
        except Exception: return None

n8 = op('/project1/null8')
i1 = op('/project1/midline/in1')
out = {
 'speed':  safe(lambda: round(n8['speed'].eval(),4)),
 'freq':   safe(lambda: round(n8['freq'].eval(),1)),
 'volume': safe(lambda: round(n8['volume'].eval(),4)),
 'h1_active': safe(lambda: round(i1['h1:hand_active'].eval(),2)),
 'h2_active': safe(lambda: round(i1['h2:hand_active'].eval(),2)),
 'h1_pinch':  safe(lambda: round(i1['h1:pinch_midpoint:distance'].eval(),4)),
 'h2_pinch':  safe(lambda: round(i1['h2:pinch_midpoint:distance'].eval(),4)),
 'hand_dist': safe(lambda: round(i1['hand_distance'].eval(),4)),
 'lvl_postfilter': rms('/project1/audiofilter2'),
 'lvl_null7':      rms('/project1/null7'),
}
print('SAMPLE'+json.dumps(out))
