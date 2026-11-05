import json
o={}
CB="\n".join([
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
"    return",
])
ge=op('/project1/zz_gesture_exec'); ge.text=CB; ge.par.active=True
o['gesture_has_pointing']= 'Pointing_Up' in ge.text
o['gesture_has_iloveyou']= 'ILoveYou' in ge.text
o['gesture_has_victory']= 'Victory' in ge.text
o['k_still_skips']= ('kk' in op('/project1/zz_okey_exec').text) and ('0xB0' in op('/project1/zz_okey_exec').text)
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('NG'+json.dumps(o))
