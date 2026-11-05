import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode  # enum EXPRESSION

adi = op('/project1/zz_spotify_in')
if hasattr(adi.par, 'active'):
    adi.par.active = True

# highpass (mao esquerda)
hpf = op('/project1/zz_hpf')
if not hpf:
    hpf = p1.create(td.audiofilterCHOP, 'zz_hpf'); hpf.nodeX=-400; hpf.nodeY=-100
hpf.par.filter = 'highpass'
hpf.par.units = 'frequency'
hpf.inputConnectors[0].connect(adi)

# lowpass = zz_filter ja existe (mao direita)
lpf = op('/project1/zz_filter')
lpf.par.filter = 'lowpass'
lpf.par.units = 'frequency'
lpf.inputConnectors[0].connect(hpf)

# saida
zo = op('/project1/zz_audioout')
zo.inputConnectors[0].connect(lpf)
zo.par.active = True
# forcar saida nos alto-falantes Realtek (evita loop no cabo)
realtek = None
for lbl in zo.par.device.menuLabels:
    if 'Realtek' in lbl: realtek = lbl; break
if realtek: zo.par.device = realtek
out['out_device'] = zo.par.device.eval()

# expressoes (ao vivo): mao esq=highpass, mao dir=lowpass, duas=volume
hp_expr  = "0 if op('null2')['h1:hand_active'] < 0.5 else min(2000.0, op('null2')['h1:pinch_midpoint:distance']/0.07*2000.0)"
lp_expr  = "22000 if op('null2')['h2:hand_active'] < 0.5 else max(300.0, min(22000.0, op('null2')['h2:pinch_midpoint:distance']/0.07*22000.0))"
vol_expr = "max(0.2, min(1.5, op('null8')['volume'])) if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9"

hpf.par.cutofffrequency.mode = EXPR; hpf.par.cutofffrequency.expr = hp_expr
lpf.par.cutofffrequency.mode = EXPR; lpf.par.cutofffrequency.expr = lp_expr
zo.par.volume.mode = EXPR;           zo.par.volume.expr = vol_expr

# visualizer le o Spotify
asp = op('/project1/audiospect1')
if asp: asp.inputConnectors[0].connect(adi)

# desligar o arquivo antigo
zt = op('/project1/zz_audiotest')
if zt: zt.par.play = False

# HUD: texto novo pro modo Spotify
tt = op('/project1/zz_modetext')
if tt:
    tt.par.text.mode = EXPR
    tt.par.text.expr = "'  SPOTIFY  ao vivo   |   esq=grave  dir=agudo  2maos=volume'"

def rms(o):
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
out['rms_in'] = rms(adi)
out['rms_out'] = rms(lpf)
out['chain'] = 'zz_spotify_in -> zz_hpf -> zz_filter(lpf) -> zz_audioout'
out['eval_nohands'] = {'hpf': round(hpf.par.cutofffrequency.eval(),0),
                       'lpf': round(lpf.par.cutofffrequency.eval(),0),
                       'vol': round(zo.par.volume.eval(),2)}
print('SC'+json.dumps(out))
