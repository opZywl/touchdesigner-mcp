import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# 1) REMOVER tudo de teclado
rm = []
for nm in ['zz_keys', 'zz_freq_ctrl', 'zz_vol_ctrl', 'zz_lpf_ctrl', 'zz_track_exec']:
    o = op('/project1/'+nm)
    if o:
        try: o.destroy(); rm.append(nm)
        except Exception: pass
old = op('/project1/zz_speed_ctrl')
if old:
    try: old.destroy(); rm.append('zz_speed_ctrl(speed)')
    except Exception: pass
out['removed'] = rm

# 2) zz_speed_ctrl = Constant CHOP com SPEED por mao (gated por modo)
sc = p1.create(td.constantCHOP, 'zz_speed_ctrl'); sc.nodeX=-650; sc.nodeY=-100
sc.par.name0 = 'speed'
N_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.7, min(1.4, 0.7 * (2 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
D_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.4, min(2.5, 0.5 * (5 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
sc.par.value0.mode = EXPR
sc.par.value0.expr = "(" + N_speed + ") if op('zz_mode')['mode'] < 0.5 else (" + D_speed + ")"

# 3) FREQ por mao (gated)
N_freq = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
          "else max(800.0, min(22000.0, 800.0 * (2 ** (op('null2')['h2:pinch_midpoint:distance']/0.06*4.78))))")
D_freq = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
          "else max(150.0, min(22000.0, 150.0 * (2 ** (op('null2')['h2:pinch_midpoint:distance']/0.06*7.2))))")
lpf = op('/project1/zz_filter')
lpf.par.cutofffrequency.mode = EXPR
lpf.par.cutofffrequency.expr = "(" + N_freq + ") if op('zz_mode')['mode'] < 0.5 else (" + D_freq + ")"

# 4) VOLUME por mao
zo = op('/project1/zz_audioout')
zo.par.volume.mode = EXPR
zo.par.volume.expr = ("max(0.2, min(1.6, op('null8')['volume'])) "
                      "if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9")

# 5) LIGAR gestos (modo + troca de faixa)
CB = "\n".join([
"import ctypes",
"def _media(vk):",
"    u = ctypes.windll.user32",
"    u.keybd_event(vk, 0, 0, 0)",
"    u.keybd_event(vk, 0, 2, 0)",
"",
"def onValueChange(channel, sampleIndex, val, prev):",
"    if val < 0.5:",
"        return",
"    nm = channel.name",
"    zm = op('/project1/zz_mode')",
"    if nm in ('h1:Victory', 'h2:Victory'):",
"        zm.par.value0 = 1",
"    elif nm in ('h1:Thumb_Up', 'h2:Thumb_Up'):",
"        zm.par.value0 = 0",
"    elif nm in ('h1:Pointing_Up', 'h2:Pointing_Up'):",
"        last = zm.fetch('last_track', 0); now = absTime.frame",
"        if now - last > 45:",
"            _media(0xB0); zm.store('last_track', now)",
"    elif nm in ('h1:ILoveYou', 'h2:ILoveYou'):",
"        last = zm.fetch('last_track', 0); now = absTime.frame",
"        if now - last > 45:",
"            _media(0xB1); zm.store('last_track', now)",
"    return",
])
ge = op('/project1/zz_gesture_exec')
if not ge:
    ge = p1.create(td.chopexecuteDAT, 'zz_gesture_exec'); ge.nodeX=-400; ge.nodeY=-350
ge.text = CB
try: ge.par.chop = 'hand_tracking/gestures'
except Exception: pass
try: ge.par.valuechange = True
except Exception: pass
ge.par.active = True

# 6) TIRAR os textos do F1 -> so camera+visualizer
op('/project1/win_fullscreen').par.winop = 'zz_mix'

# 7) padrao NORMAL
op('/project1/zz_mode').par.value0 = 0

out['speed_now'] = round(sc['speed'].eval(),3)
out['freq_now'] = round(lpf.par.cutofffrequency.eval(),0)
out['vol_now'] = round(zo.par.volume.eval(),2)
out['gesture_active'] = str(ge.par.active.eval())
out['winop'] = str(op('/project1/win_fullscreen').par.winop.eval())
out['mode'] = op('/project1/zz_mode')['mode'].eval()
print('AH'+json.dumps(out))
