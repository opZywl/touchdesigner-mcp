import json
out = {}
# tipos: 0=NORMAL(vermelho) 1=DJ(verde) 2=NEXT(azul) 3=PREV(roxo)
ball = op('/project1/zz_ball')
EXPR = ball.par.fillcolorr.mode  # ja esta EXPRESSION
ball.par.fillcolorr.expr = "[1.0, 0.1, 0.1, 0.6][int(op('zz_mode').fetch('flash_type', 0))]"
ball.par.fillcolorg.expr = "[0.15, 1.0, 0.4, 0.2][int(op('zz_mode').fetch('flash_type', 0))]"
ball.par.fillcolorb.expr = "[0.1, 0.2, 1.0, 1.0][int(op('zz_mode').fetch('flash_type', 0))]"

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
"    now = absTime.frame",
"    if nm in ('h1:Victory', 'h2:Victory'):",
"        zm.par.value0 = 1; zm.store('flash_frame', now); zm.store('flash_type', 1)",
"    elif nm in ('h1:Thumb_Up', 'h2:Thumb_Up'):",
"        zm.par.value0 = 0; zm.store('flash_frame', now); zm.store('flash_type', 0)",
"    elif nm in ('h1:Pointing_Up', 'h2:Pointing_Up'):",
"        last = zm.fetch('last_track', 0)",
"        if now - last > 45:",
"            _media(0xB0); zm.store('last_track', now); zm.store('flash_frame', now); zm.store('flash_type', 2)",
"    elif nm in ('h1:ILoveYou', 'h2:ILoveYou'):",
"        last = zm.fetch('last_track', 0)",
"        if now - last > 45:",
"            _media(0xB1); zm.store('last_track', now); zm.store('flash_frame', now); zm.store('flash_type', 3)",
"    return",
])
op('/project1/zz_gesture_exec').text = CB
op('/project1/zz_mode').store('flash_type', 0)

out['fill_r']=ball.par.fillcolorr.expr[:50]
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('BC2'+json.dumps(out))
