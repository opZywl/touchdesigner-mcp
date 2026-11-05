import json
out = {}
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# ---- gesto: modos + troca de faixa (teclas de midia globais) ----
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
"            _media(0xB0)",
"            zm.store('last_track', now)",
"    elif nm in ('h1:ILoveYou', 'h2:ILoveYou'):",
"        last = zm.fetch('last_track', 0); now = absTime.frame",
"        if now - last > 45:",
"            _media(0xB1)",
"            zm.store('last_track', now)",
"    return",
])
op('/project1/zz_gesture_exec').text = CB

# ---- SPEED: NORMAL suave / DJ extremo (ambos manipulam; limpo sem mao) ----
N_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.7, min(1.4, 0.7 * (2 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
D_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.4, min(2.5, 0.5 * (5 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
sc = op('/project1/zz_speed_ctrl')
sc.par.value0.mode = EXPR
sc.par.value0.expr = "(" + N_speed + ") if op('zz_mode')['mode'] < 0.5 else (" + D_speed + ")"

# ---- FREQ: NORMAL suave / DJ extremo ----
N_freq = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
          "else max(800.0, min(22000.0, 800.0 * (2 ** (op('null2')['h2:pinch_midpoint:distance']/0.06*4.78))))")
D_freq = ("22000 if op('null2')['h2:hand_active'] < 0.5 "
          "else max(150.0, min(22000.0, 150.0 * (2 ** (op('null2')['h2:pinch_midpoint:distance']/0.06*7.2))))")
lpf = op('/project1/zz_filter')
lpf.par.cutofffrequency.mode = EXPR
lpf.par.cutofffrequency.expr = "(" + N_freq + ") if op('zz_mode')['mode'] < 0.5 else (" + D_freq + ")"

# volume igual nos dois modos (manipula com 2 maos, limpo sem)
zo = op('/project1/zz_audioout')
zo.par.volume.mode = EXPR
zo.par.volume.expr = ("max(0.2, min(1.6, op('null8')['volume'])) "
                      "if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9")

out['mode'] = op('/project1/zz_mode')['mode'].eval()
out['speed_eval'] = round(sc['speed'].eval(),3)
out['freq_eval'] = round(lpf.par.cutofffrequency.eval(),0)
out['ge_active'] = str(op('/project1/zz_gesture_exec').par.active.eval())
print('MT'+json.dumps(out))
