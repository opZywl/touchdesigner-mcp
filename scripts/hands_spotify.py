import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# 1) controle de SPEED (le pelo motor varispeed): mao esquerda, exponencial 0.5x..2x
sc = op('/project1/zz_speed_ctrl')
if not sc:
    sc = p1.create(td.constantCHOP, 'zz_speed_ctrl'); sc.nodeX=-650; sc.nodeY=-100
sc.par.name0 = 'speed'
sc.par.value0.mode = EXPR
sc.par.value0.expr = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
                      "else max(0.5, min(2.0, 0.5 * (4 ** (op('null2')['h1:pinch_midpoint:distance'] / 0.07))))")

# 2) FREQ: mao direita -> lowpass cutoff
lpf = op('/project1/zz_filter')
lpf.par.filter = 'lowpass'; lpf.par.units = 'frequency'
lpf.par.cutofffrequency.mode = EXPR
lpf.par.cutofffrequency.expr = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
                                "else max(300.0, min(22000.0, op('null2')['h2:pinch_midpoint:distance']/0.07*22000.0))")

# 3) VOLUME: duas maos -> distancia
zo = op('/project1/zz_audioout')
zo.par.volume.mode = EXPR
zo.par.volume.expr = ("max(0.2, min(1.5, op('null8')['volume'])) "
                      "if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9")

# HUD
tt = op('/project1/zz_modetext')
if tt:
    tt.par.text.mode = EXPR
    tt.par.text.expr = "'  SPOTIFY ao vivo (buffer ~1s)   |   mao ESQ = velocidade   mao DIR = frequencia   2 maos = volume'"

out['speed_eval_nohands'] = round(sc['speed'].eval() if sc.numChans else -1, 3)
out['cutoff_eval'] = round(lpf.par.cutofffrequency.eval(), 0)
out['vol_eval'] = round(zo.par.volume.eval(), 2)
out['speed_chan'] = [c.name for c in sc.chans()]
print('HS'+json.dumps(out))
