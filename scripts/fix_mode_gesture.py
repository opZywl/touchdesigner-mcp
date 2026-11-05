import json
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
"    elif nm in ('h1:Thumb_Up','h2:Thumb_Up','h1:Closed_Fist','h2:Closed_Fist'):",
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
ge=op('/project1/zz_gesture_exec')
ge.text=CB
ge.par.active=True
# destrava: volta pro NORMAL agora
op('/project1/zz_mode').par.value0=0
out={'mode_now':op('/project1/zz_mode')['mode'].eval(),'ge_active':str(ge.par.active.eval()),
     'has_fist':'Closed_Fist' in ge.text}
import json as j; project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
print('FMG'+j.dumps(out))
