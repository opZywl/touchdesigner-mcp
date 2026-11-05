import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# estado de modo (Constant CHOP): 0 = NORMAL, 1 = DJ. Padrao NORMAL.
zm = op('/project1/zz_mode')
if not zm:
    zm = p1.create(td.constantCHOP, 'zz_mode'); zm.nodeX = -400; zm.nodeY = -200
zm.par.name0 = 'mode'
zm.par.value0 = 0
out['zz_mode'] = zm.path

zt = op('/project1/zz_audiotest'); zf = op('/project1/zz_filter'); zo = op('/project1/zz_audioout')

dj_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
            "else max(0.5, min(2.0, 0.5 * (4 ** (op('null2')['h1:pinch_midpoint:distance'] / 0.07))))")
dj_freq  = "22000 if op('null2')['h2:hand_active'] < 0.5 else max(400, op('null8')['freq'])"
dj_vol   = ("max(0.2, min(1.5, op('null8')['volume'])) "
            "if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9")

spd = "1.0 if op('zz_mode')['mode'] < 0.5 else (" + dj_speed + ")"
frq = "22000 if op('zz_mode')['mode'] < 0.5 else (" + dj_freq + ")"
vol = "0.9 if op('zz_mode')['mode'] < 0.5 else (" + dj_vol + ")"

zt.par.speed.mode = EXPR;            zt.par.speed.expr = spd
zf.par.cutofffrequency.mode = EXPR;  zf.par.cutofffrequency.expr = frq
zo.par.volume.mode = EXPR;           zo.par.volume.expr = vol

out['eval_mode0_natural'] = {'speed': round(zt.par.speed.eval(),3),
                             'cutoff': round(zf.par.cutofffrequency.eval(),1),
                             'volume': round(zo.par.volume.eval(),3)}
# teste: forcar DJ e reavaliar (sem maos ainda da 1.0/22000/0.9 pq mao inativa)
zm.par.value0 = 1
out['eval_mode1_djnohands'] = {'speed': round(zt.par.speed.eval(),3),
                               'cutoff': round(zf.par.cutofffrequency.eval(),1),
                               'volume': round(zo.par.volume.eval(),3)}
zm.par.value0 = 0  # volta pro padrao NORMAL
print('PA'+json.dumps(out))
