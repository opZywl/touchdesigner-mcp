import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

# Keyboard In
k = op('/project1/zz_keys')
if not k:
    k = p1.create(td.keyboardinCHOP, 'zz_keys'); k.nodeX=-780; k.nodeY=200
k.par.keys = 'up down left right a z n b space'
k.par.active = True

def mk_speed(name, x, y, expr, mn, mx, rv):
    s = op('/project1/'+name)
    if s and s.type != 'speed':
        s.destroy(); s = None
    if not s:
        s = p1.create(td.speedCHOP, name); s.nodeX=x; s.nodeY=y
    s.par.constant1.mode = EXPR; s.par.constant1.expr = expr
    try: s.par.limittype = 'clamp'
    except Exception: pass
    s.par.min = mn; s.par.max = mx; s.par.resetvalue = rv
    s.par.reset.mode = EXPR; s.par.reset.expr = "op('zz_keys')['kspace']"
    try: s.par.resetonstart = True
    except Exception: pass
    return s

sp = mk_speed('zz_speed_ctrl', -650, -100, "(op('zz_keys')['kup'] - op('zz_keys')['kdown']) * 1.2", 0.4, 2.5, 1.0)
fq = mk_speed('zz_freq_ctrl',  -650,  80,  "(op('zz_keys')['kright'] - op('zz_keys')['kleft']) * 7000.0", 150.0, 22000.0, 22000.0)
vl = mk_speed('zz_vol_ctrl',   -650, 260,  "(op('zz_keys')['ka'] - op('zz_keys')['kz']) * 0.7", 0.2, 1.6, 0.9)

spch = sp.chans()[0].name; fqch = fq.chans()[0].name; vlch = vl.chans()[0].name

# bind freq + volume (speed: engine ja le op('zz_speed_ctrl')[0])
lpf = op('/project1/zz_filter'); lpf.par.cutofffrequency.mode = EXPR
lpf.par.cutofffrequency.expr = "op('zz_freq_ctrl')['%s']" % fqch
zo = op('/project1/zz_audioout'); zo.par.volume.mode = EXPR
zo.par.volume.expr = "op('zz_vol_ctrl')['%s']" % vlch

# track change exec (N=next, B=prev) via teclas de midia globais
TCB = "\n".join([
"import ctypes",
"def _m(vk):",
"    u = ctypes.windll.user32",
"    u.keybd_event(vk, 0, 0, 0); u.keybd_event(vk, 0, 2, 0)",
"def onValueChange(channel, sampleIndex, val, prev):",
"    if val < 0.5:",
"        return",
"    if channel.name == 'kn':",
"        _m(0xB0)",
"    elif channel.name == 'kb':",
"        _m(0xB1)",
"    return",
])
te = op('/project1/zz_track_exec')
if not te:
    te = p1.create(td.chopexecuteDAT, 'zz_track_exec'); te.nodeX=-780; te.nodeY=400
te.text = TCB
try: te.par.chop = 'zz_keys'
except Exception: pass
try: te.par.valuechange = True
except Exception: pass
for pn in ['offtoon','ontooff','whileon','whileoff']:
    try: setattr(te.par, pn, False)
    except Exception: pass
try: te.par.active = True
except Exception: pass

# HUD legenda teclado
tt = op('/project1/zz_modetext')
tt.par.text.mode = EXPR
tt.par.text.expr = "'  SPOTIFY DJ (teclado)   ^v=velocidade   <>=frequencia   A/Z=volume   N/B=faixa   espaco=reset'"

out['speed_chan'] = spch
out['evals'] = {'speed': round(sp[spch].eval(),2), 'freq': round(fq[fqch].eval(),0), 'vol': round(vl[vlch].eval(),2)}
out['ge_disabled'] = True
# desligar o gesto de modo antigo (sem camera nao serve) pra nao confundir
g = op('/project1/zz_gesture_exec')
if g:
    try: g.par.active = False
    except Exception: pass
print('KBD'+json.dumps(out))
