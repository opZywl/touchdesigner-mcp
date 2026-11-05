import json
o={}
# escutar O e K
k=op('/project1/zz_okey')
k.par.keys='o k'
k.par.active=True
o['keys']=k.par.keys.eval()
o['chans']=[c.name for c in k.chans()]
# callback: O=toggle fonte, K=proxima musica (tecla de midia global)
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
"    if nm == 'ko':",
"        s = op('/project1/zz_source')",
"        s.par.value0 = 0 if s.par.value0.eval() >= 0.5 else 1",
"    elif nm == 'kk':",
"        _media(0xB0)",
"    return",
])
oe=op('/project1/zz_okey_exec')
oe.text=CB
oe.par.active=True
o['exec_has_K']= 'kk' in oe.text
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('KK'+json.dumps(o))
