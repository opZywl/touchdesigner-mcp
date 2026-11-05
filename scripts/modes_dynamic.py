import json
out = {}
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# ranges DJ mais dinamicos
dj_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
            "else max(0.4, min(2.5, 0.5 * (5 ** (op('null2')['h1:pinch_midpoint:distance'] / 0.06))))")
dj_freq  = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
            "else max(150.0, min(22000.0, 150.0 * (2 ** (op('null2')['h2:pinch_midpoint:distance']/0.06*7.2))))")
dj_vol   = ("max(0.2, min(1.6, op('null8')['volume'])) "
            "if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9")

# SPEED (gate por modo)
sc = op('/project1/zz_speed_ctrl')
sc.par.value0.mode = EXPR
sc.par.value0.expr = "1.0 if op('zz_mode')['mode'] < 0.5 else (" + dj_speed + ")"

# FREQ (gate por modo) + filtro mais marcante
lpf = op('/project1/zz_filter')
lpf.par.cutofffrequency.mode = EXPR
lpf.par.cutofffrequency.expr = "22000 if op('zz_mode')['mode'] < 0.5 else (" + dj_freq + ")"
try: lpf.par.rolloff = 24
except Exception: pass

# VOLUME (gate por modo)
zo = op('/project1/zz_audioout')
zo.par.volume.mode = EXPR
zo.par.volume.expr = "0.9 if op('zz_mode')['mode'] < 0.5 else (" + dj_vol + ")"

# HUD minimo: so a palavra do modo, pequeno, canto
tt = op('/project1/zz_modetext')
tt.par.text.mode = EXPR
tt.par.text.expr = "'  DJ' if op('zz_mode')['mode'] > 0.5 else '  NORMAL'"
for pn,v in [('fontsizex',28),('alignx','left'),('aligny','top')]:
    try: setattr(tt.par,pn,v)
    except Exception: pass

# default NORMAL
op('/project1/zz_mode').par.value0 = 0

# garantir gesto ligado (Victory=DJ, ThumbUp=Normal)
ge = op('/project1/zz_gesture_exec')
out['gesture_active'] = str(ge.par.active.eval()) if ge else 'MISSING'
out['gesture_chop'] = str(ge.par.chop.eval()) if ge else '?'

out['mode_now'] = op('/project1/zz_mode')['mode'].eval()
out['speed_eval'] = round(sc['speed'].eval(),3)
out['freq_eval'] = round(lpf.par.cutofffrequency.eval(),0)
out['vol_eval'] = round(zo.par.volume.eval(),2)
print('MD'+json.dumps(out))
