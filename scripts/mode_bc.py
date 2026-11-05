import td, json
out = {}
p1 = op('/project1')
def tryset(o, pn, v):
    try:
        setattr(o.par, pn, v); return True
    except Exception:
        return False

# ============ PARTE B: gesto Victory alterna o modo ============
CB = """# alterna MODO NORMAL/DJ quando QUALQUER mao faz Victory (borda de subida + debounce)
def onValueChange(channel, sampleIndex, val, prev):
\tif channel.name in ('h1:Victory','h2:Victory') and val >= 0.5 and (prev is None or prev < 0.5):
\t\tzm = op('/project1/zz_mode')
\t\tlast = zm.fetch('last_toggle', 0)
\t\tnow = absTime.frame
\t\tif now - last > 30:
\t\t\tcur = zm.par.value0.eval()
\t\t\tzm.par.value0 = 0 if cur >= 0.5 else 1
\t\t\tzm.store('last_toggle', now)
\treturn
"""
ge = op('/project1/zz_gesture_exec')
if not ge:
    ge = p1.create(td.chopexecuteDAT, 'zz_gesture_exec'); ge.nodeX=-400; ge.nodeY=-350
ge.text = CB
tryset(ge, 'chop', 'hand_tracking/gestures')
for pn in ['valuechange']:
    tryset(ge, pn, True)
for pn in ['offtoon','ontooff','whileon','whileoff','valueschanged','onseqchange']:
    tryset(ge, pn, False)
tryset(ge, 'active', True)
out['gesture_exec'] = ge.path
out['ge_chop'] = str(ge.par.chop.eval())

# ============ PARTE C: display do modo (Text TOP) sobre a composicao ============
tt = op('/project1/zz_modetext')
if not tt:
    tt = p1.create(td.textTOP, 'zz_modetext'); tt.nodeX=200; tt.nodeY=200
tt.par.text.mode = op('/project1/zz_audiotest').par.speed.mode  # EXPRESSION enum
tt.par.text.expr = "'  ✌ MODO DJ  -  maos controlam' if op('zz_mode')['mode'] > 0.5 else '  MODO NORMAL  -  Victory pra DJ'"
out['textTOP'] = tt.path
# layout/estilo (defensivo)
for pn,v in [('resolutionw',1280),('resolutionh',720),('outputresolution','custom'),
             ('fontsizex',42),('alignx','left'),('aligny','top'),
             ('fontcolorr',1.0),('fontcolorg',1.0),('fontcolorb',1.0),('fontcolora',1.0),
             ('bgcolorr',0.0),('bgcolorg',0.0),('bgcolorb',0.0),('bgcolora',0.0)]:
    tryset(tt, pn, v)
# cor verde no DJ (se os params existirem)
try:
    tt.par.fontcolorr.expr = "0.2 if op('zz_mode')['mode']>0.5 else 1.0"
    tt.par.fontcolorr.mode = tt.par.text.mode
    tt.par.fontcolorb.expr = "0.4 if op('zz_mode')['mode']>0.5 else 1.0"
    tt.par.fontcolorb.mode = tt.par.text.mode
    out['color_expr'] = 'ok'
except Exception as e:
    out['color_expr'] = 'skip:'+repr(e)[:60]

# Over TOP: texto (frente) sobre zz_mix (fundo)
hud = op('/project1/zz_hud')
if not hud:
    hud = p1.create(td.overTOP, 'zz_hud'); hud.nodeX=400; hud.nodeY=0
hud.inputConnectors[0].connect(tt)
hud.inputConnectors[1].connect(op('/project1/zz_mix'))
out['hud'] = hud.path
out['hud_inputs'] = [c.path for c in hud.inputs]

# F1 passa a mostrar o HUD
w = op('/project1/win_fullscreen')
tryset(w, 'winop', 'zz_hud')
out['winop'] = str(w.par.winop.eval())

out['mode_now'] = op('/project1/zz_mode')['mode'].eval()
print('BC'+json.dumps(out))
