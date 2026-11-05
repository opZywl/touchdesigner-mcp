import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode
ZH = "op('zz_hands')"

N_speed = "1.0 if %s['left_active']<0.5 else max(0.7, min(1.4, 1.5 ** ((%s['left_pinch']-0.08)/0.08)))" % (ZH,ZH)
D_speed = "1.0 if %s['left_active']<0.5 else max(0.4, min(2.5, 2.0 ** ((%s['left_pinch']-0.08)/0.08)))" % (ZH,ZH)
SPD = "(" + N_speed + ") if op('zz_mode')['mode']<0.5 else (" + D_speed + ")"
N_freq = "22000 if %s['right_active']<0.5 else max(800.0, min(22000.0, 800.0*(27.5**(%s['right_pinch']/0.16))))" % (ZH,ZH)
D_freq = "22000 if %s['right_active']<0.5 else max(150.0, min(22000.0, 150.0*(150.0**(%s['right_pinch']/0.16))))" % (ZH,ZH)
FRQ = "(" + N_freq + ") if op('zz_mode')['mode']<0.5 else (" + D_freq + ")"
VOL = "max(0.2, min(1.6, op('null8')['volume'])) if (%s['left_active']>0.5 and %s['right_active']>0.5) else 0.9" % (ZH,ZH)

# zz_ctrl: 3 canais (speed, freq, volume) com as expressoes de mao
zc = op('/project1/zz_ctrl')
if not zc:
    zc = p1.create(td.constantCHOP, 'zz_ctrl'); zc.nodeX=-700; zc.nodeY=-250
for i,(nm,ex) in enumerate([('speed',SPD),('freq',FRQ),('volume',VOL)]):
    ts = getattr(zc.par, 'name%d'%i, None)
    if ts is not None: ts.val = nm
    p = getattr(zc.par, 'value%d'%i, None)
    if p is not None:
        p.mode = EXPR; p.expr = ex

# zz_ctrl_lag: Lag CHOP -> suaviza
zl = op('/project1/zz_ctrl_lag')
if not zl:
    zl = p1.create(td.lagCHOP, 'zz_ctrl_lag'); zl.nodeX=-500; zl.nodeY=-250
zl.inputConnectors[0].connect(zc)
applied = []
for pn,v in [('lag1',0.08),('lag2',0.12),('lag',0.1),('lagrise',0.08),('lagfall',0.12)]:
    try: setattr(zl.par, pn, v); applied.append(pn)
    except Exception: pass
out['lag_pars_set'] = applied
out['lag_chans'] = [c.name for c in zl.chans()]

# params leem o valor LAGADO
op('/project1/zz_audiotest').par.speed.mode = EXPR;            op('/project1/zz_audiotest').par.speed.expr = "op('zz_ctrl_lag')['speed']"
op('/project1/zz_filter').par.cutofffrequency.mode = EXPR;     op('/project1/zz_filter').par.cutofffrequency.expr = "op('zz_ctrl_lag')['freq']"
op('/project1/zz_audioout').par.volume.mode = EXPR;            op('/project1/zz_audioout').par.volume.expr = "op('zz_ctrl_lag')['volume']"

# varispeed engine le zz_ctrl_lag (canal speed) em vez de zz_speed_ctrl
cb = op('/project1/zz_vs_callbacks')
cb.text = cb.text.replace("op('zz_speed_ctrl')", "op('zz_ctrl_lag')")
out['engine_repointed'] = "zz_ctrl_lag" in cb.text

out['eval_nohands'] = {'speed': round(op('/project1/zz_audiotest').par.speed.eval(),3),
                       'freq': round(op('/project1/zz_filter').par.cutofffrequency.eval(),0),
                       'vol': round(op('/project1/zz_audioout').par.volume.eval(),3)}
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('LAG'+json.dumps(out))
