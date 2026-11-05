import json
out = {}
def rms(o):
    try:
        a = o.numpyArray()
        if a is None: return None
        return round(float((a**2).mean()**0.5), 6)
    except Exception as e:
        return 'ERR:'+repr(e)

dp = op('/project1/Dafpt_Punk___Technologic__Official_Audio_')
zt = op('/project1/zz_audiotest')

# garantir zz tocando pra comparar
try: zt.par.play = True
except Exception: pass

for nm, o in [('Dafpt', dp), ('zz_audiotest', zt)]:
    if not o: out[nm] = 'MISSING'; continue
    out[nm] = {
        'play': str(o.par.play.eval()),
        'speed': round(o.par.speed.eval(), 3),
        'file': o.par.file.eval().split('/')[-1].split('\\')[-1][:50],
        'numChans': o.numChans,
        'numSamples': o.numSamples,
        'rate': o.rate,
        'rms': rms(o),
        'errors': [str(e)[:80] for e in (o.errors(recurse=False) if hasattr(o,'errors') else [])][:3],
        'warnings': [str(w)[:80] for w in (o.warnings(recurse=False) if hasattr(o,'warnings') else [])][:3],
    }

# fonte do null7 e niveis
n7 = op('/project1/null7')
out['null7'] = {'inputs':[c.path for c in n7.inputs], 'rms': rms(n7)} if n7 else 'MISSING'
af = op('/project1/audiofilter2')
out['audiofilter2'] = {'inputs':[c.path for c in af.inputs], 'rms': rms(af)} if af else 'MISSING'
print('SRC'+json.dumps(out))
