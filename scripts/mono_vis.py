import td, json
out = {}
p1 = op('/project1')

# Math CHOP que combina os 2 canais do Spotify em 1 (mono) pro visualizer
mono = op('/project1/zz_mono')
if not mono:
    mono = p1.create(td.mathCHOP, 'zz_mono'); mono.nodeX=-450; mono.nodeY=-250
mono.inputConnectors[0].connect(op('/project1/zz_spotify_in'))
applied = None
for v in ['average', 'avg', 1]:
    try:
        mono.par.chanop = v; applied = mono.par.chanop.eval(); break
    except Exception: pass
out['chanop'] = applied
out['mono_chans'] = mono.numChans

# audiospect le o mono
asp = op('/project1/audiospect1')
try: asp.par.scope = '*'
except Exception: pass
asp.inputConnectors[0].connect(mono)
try: asp.cook(force=True)
except Exception: pass
out['audiospect_chans'] = asp.numChans
out['resample_chans'] = op('/project1/resample1').numChans

try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('MV'+json.dumps(out))
