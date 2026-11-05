import td, json
out = {}
p1 = op('/project1')

# 1) Audio Device In no cabo do Spotify
adi = op('/project1/zz_spotify_in')
if not adi:
    adi = p1.create(td.audiodeviceinCHOP, 'zz_spotify_in'); adi.nodeX=-600; adi.nodeY=-100
# achar o label exato do CABLE Output
cable = None
for lbl in adi.par.device.menuLabels:
    if 'CABLE Output' in lbl:
        cable = lbl; break
if cable:
    adi.par.device = cable
out['in_device_set'] = adi.par.device.eval()
out['in_active'] = str(adi.par.active.eval()) if hasattr(adi.par,'active') else '?'

# 2) Pitch shift
ps = op('/project1/zz_pitch')
if not ps:
    ps = p1.create(td.audiopitchshiftCHOP, 'zz_pitch'); ps.nodeX=-400; ps.nodeY=-100
ps.inputConnectors[0].connect(adi)
# inspecionar params do pitch
out['pitch_pars'] = {}
for pg in ps.pars():
    nm = pg.name.lower()
    if any(k in nm for k in ['pitch','transpose','semitone','shift','formant','ratio','octave','mix','drywet']):
        try: out['pitch_pars'][pg.name] = str(pg.eval())[:30]
        except Exception: pass

# nivel atual (Spotify ainda nao roteado -> deve ser ~0)
def rms(o):
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR'
out['rms_spotify_in'] = rms(adi)
out['in_numchans'] = adi.numChans
print('SI'+json.dumps(out))
