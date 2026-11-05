import json
out = {}
p1 = op('/project1')
EXPR = op('/project1/zz_modetext').par.text.mode

# flag do visual: 1 = novo (prominente), 0 = antigo. Default novo.
zv = op('/project1/zz_visual')
if not zv:
    import td
    zv = p1.create(td.constantCHOP, 'zz_visual'); zv.nodeX=-700; zv.nodeY=400
zv.par.name0 = 'v'; zv.par.value0 = 1

# tecla B (alterna visual) junto de O e K
k = op('/project1/zz_okey')
k.par.keys = 'o k b'
oe = op('/project1/zz_okey_exec')
oe.text = "\n".join([
"import ctypes",
"def _media(vk):",
"    u = ctypes.windll.user32; u.keybd_event(vk,0,0,0); u.keybd_event(vk,0,2,0)",
"def onValueChange(channel, sampleIndex, val, prev):",
"    if val < 0.5: return",
"    nm = channel.name",
"    if nm == 'ko':",
"        s=op('/project1/zz_source'); s.par.value0 = 0 if s.par.value0.eval()>=0.5 else 1",
"    elif nm == 'kk':",
"        _media(0xB0)",
"    elif nm == 'kb':",
"        v=op('/project1/zz_visual'); v.par.value0 = 0 if v.par.value0.eval()>=0.5 else 1",
"    return",
])

# COntrols: deixar circle_radius/bar_size/graphamp dependentes do flag (novo=prominente / antigo=original)
ctrl = op('/project1/COntrols')
targets = {'circle_radius': (0.04, 0.02), 'bar_size': (0.022, 0.01), 'graphamp': (7.0, 3.0)}
applied = {}
for i in range(12):
    for nf, vf in [('const%dname','const%dvalue'), ('name%d','value%d')]:
        npar = getattr(ctrl.par, nf % i, None); vpar = getattr(ctrl.par, vf % i, None)
        if npar is not None and vpar is not None:
            nm = npar.eval()
            if nm in targets and nm not in applied:
                new, old = targets[nm]
                vpar.mode = EXPR
                vpar.expr = "%s if op('zz_visual')['v']>0.5 else %s" % (new, old)
                applied[nm] = (nf % i, vf % i)
out['applied'] = applied
out['visual_now'] = zv['v'].eval()
out['keys'] = k.par.keys.eval()
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('VIS'+json.dumps(out))
