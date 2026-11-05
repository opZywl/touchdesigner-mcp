import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

def tryset(o, pn, v):
    try: setattr(o.par, pn, v); return True
    except Exception: return False

# 1) bolinha (Circle TOP) — verde no DJ, vermelha no NORMAL
ball = op('/project1/zz_ball')
if not ball:
    ball = p1.create(td.circleTOP, 'zz_ball'); ball.nodeX=300; ball.nodeY=300
for pn,v in [('resolutionw',1280),('resolutionh',720),('outputresolution','custom')]:
    tryset(ball, pn, v)
for pn,v in [('radius',0.05),('radiusx',0.05),('radiusy',0.089),('centerx',0.9),('centery',0.86)]:
    tryset(ball, pn, v)
for pn,v in [('bgcolorr',0.0),('bgcolorg',0.0),('bgcolorb',0.0),('bgcolora',0.0)]:
    tryset(ball, pn, v)
ok_r = tryset(ball,'fillcolorr',0.0)
if ok_r:
    ball.par.fillcolorr.mode = EXPR; ball.par.fillcolorr.expr = "0.1 if op('zz_mode')['mode']>0.5 else 1.0"
    ball.par.fillcolorg.mode = EXPR; ball.par.fillcolorg.expr = "1.0 if op('zz_mode')['mode']>0.5 else 0.15"
    ball.par.fillcolorb.mode = EXPR; ball.par.fillcolorb.expr = "0.2 if op('zz_mode')['mode']>0.5 else 0.1"
    tryset(ball,'fillcolora',1.0)
out['fill_ok']=ok_r
out['ball_pars']=[pg.name for pg in ball.pars() if any(k in pg.name.lower() for k in ['radius','center','fillcolor','fillalpha'])][:14]

# 2) Level TOP controla a piscada (opacity decai apos a troca)
lvl = op('/project1/zz_ball_op')
if not lvl:
    lvl = p1.create(td.levelTOP, 'zz_ball_op'); lvl.nodeX=450; lvl.nodeY=300
lvl.inputConnectors[0].connect(ball)
flash = "max(0.0, 1.0 - (absTime.frame - op('zz_mode').fetch('flash_frame', -9999.0)) / 40.0)"
op_ok = tryset(lvl,'opacity',1.0)
if op_ok:
    lvl.par.opacity.mode = EXPR; lvl.par.opacity.expr = flash
out['opacity_ok']=op_ok
out['lvl_pars']=[pg.name for pg in lvl.pars() if 'opac' in pg.name.lower() or 'gain' in pg.name.lower()][:6]

# 3) Over TOP: bolinha sobre a composicao
view = op('/project1/zz_view')
if not view:
    view = p1.create(td.overTOP, 'zz_view'); view.nodeX=600; view.nodeY=100
view.inputConnectors[0].connect(lvl)
view.inputConnectors[1].connect(op('/project1/zz_mix'))
op('/project1/win_fullscreen').par.winop = 'zz_view'
out['winop']=str(op('/project1/win_fullscreen').par.winop.eval())

# 4) gesto: ao trocar de modo grava flash_frame (dispara a piscada)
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
"        zm.par.value0 = 1; zm.store('flash_frame', absTime.frame)",
"    elif nm in ('h1:Thumb_Up', 'h2:Thumb_Up'):",
"        zm.par.value0 = 0; zm.store('flash_frame', absTime.frame)",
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
op('/project1/zz_gesture_exec').text = CB
op('/project1/zz_mode').store('flash_frame', -9999.0)

try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('BALL'+json.dumps(out))
