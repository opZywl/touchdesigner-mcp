import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode
def ts(o, pn, v):
    try: setattr(o.par, pn, v); return True
    except Exception: return False

N2 = "op('null2')"
# 1) zz_hands: identifica ESQ/DIR pela handedness (nao pelo slot)
LP = ("(%s['h1:pinch_midpoint:distance'] if %s['h1:Leftness']>0.5 else "
      "(%s['h2:pinch_midpoint:distance'] if %s['h2:Leftness']>0.5 else 0.0))" % (N2,N2,N2,N2))
LA = ("(1.0 if ((%s['h1:hand_active']>0.5 and %s['h1:Leftness']>0.5) or "
      "(%s['h2:hand_active']>0.5 and %s['h2:Leftness']>0.5)) else 0.0)" % (N2,N2,N2,N2))
RP = ("(%s['h1:pinch_midpoint:distance'] if %s['h1:Rightness']>0.5 else "
      "(%s['h2:pinch_midpoint:distance'] if %s['h2:Rightness']>0.5 else 0.0))" % (N2,N2,N2,N2))
RA = ("(1.0 if ((%s['h1:hand_active']>0.5 and %s['h1:Rightness']>0.5) or "
      "(%s['h2:hand_active']>0.5 and %s['h2:Rightness']>0.5)) else 0.0)" % (N2,N2,N2,N2))
zh = op('/project1/zz_hands')
if not zh:
    zh = p1.create(td.constantCHOP, 'zz_hands'); zh.nodeX=-500; zh.nodeY=-400
pairs = [('left_pinch',LP),('left_active',LA),('right_pinch',RP),('right_active',RA)]
for i,(nm,ex) in enumerate(pairs):
    ts(zh, 'name%d'%i, nm)
    p = getattr(zh.par, 'value%d'%i, None)
    if p is not None:
        p.mode = EXPR; p.expr = ex
out['zh_chans'] = [c.name for c in zh.chans()]

# 2) SPEED = mao ESQUERDA, centrado em 1.0 (pinca neutra ~0.08 = padrao)
ZH = "op('zz_hands')"
D_speed = "1.0 if %s['left_active']<0.5 else max(0.4, min(2.5, 2.0 ** ((%s['left_pinch']-0.08)/0.08)))" % (ZH,ZH)
N_speed = "1.0 if %s['left_active']<0.5 else max(0.7, min(1.4, 1.5 ** ((%s['left_pinch']-0.08)/0.08)))" % (ZH,ZH)
SPD = "(" + N_speed + ") if op('zz_mode')['mode']<0.5 else (" + D_speed + ")"
op('/project1/zz_speed_ctrl').par.value0.mode = EXPR
op('/project1/zz_speed_ctrl').par.value0.expr = SPD
op('/project1/zz_audiotest').par.speed.mode = EXPR
op('/project1/zz_audiotest').par.speed.expr = SPD

# 3) FREQ = mao DIREITA (exp: fechada=grave, aberta=cheio)
D_freq = "22000 if %s['right_active']<0.5 else max(150.0, min(22000.0, 150.0*(150.0**(%s['right_pinch']/0.16))))" % (ZH,ZH)
N_freq = "22000 if %s['right_active']<0.5 else max(800.0, min(22000.0, 800.0*(27.5**(%s['right_pinch']/0.16))))" % (ZH,ZH)
FRQ = "(" + N_freq + ") if op('zz_mode')['mode']<0.5 else (" + D_freq + ")"
op('/project1/zz_filter').par.cutofffrequency.mode = EXPR
op('/project1/zz_filter').par.cutofffrequency.expr = FRQ

# 4) VOLUME = duas maos (esq E dir presentes) -> hand_distance
VOL = ("max(0.2, min(1.6, op('null8')['volume'])) if (%s['left_active']>0.5 and %s['right_active']>0.5) else 0.9" % (ZH,ZH))
op('/project1/zz_audioout').par.volume.mode = EXPR
op('/project1/zz_audioout').par.volume.expr = VOL

# 5) VISUALIZER le o som JA MANIPULADO (pos-filtro) -> transmite o que se ouve
mono = op('/project1/zz_mono')
mono.inputConnectors[0].connect(op('/project1/zz_filter'))
op('/project1/audiospect1').inputConnectors[0].connect(mono)

out['speed_now'] = round(op('/project1/zz_speed_ctrl')['speed'].eval(),3)
out['freq_now'] = round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
out['mono_in'] = [c.path.split('/project1/')[-1] for c in mono.inputs]
out['audiospect_chans'] = op('/project1/audiospect1').numChans
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('BH'+json.dumps(out))
