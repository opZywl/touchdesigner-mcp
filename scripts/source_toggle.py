import td, json
out = {}
p1 = op('/project1')
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

def ts(o, pn, v):
    try: setattr(o.par, pn, v); return True
    except Exception: return False

# expressao de speed por mao (NORMAL suave / DJ extremo)
N_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.7, min(1.4, 0.7 * (2 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
D_speed = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
           "else max(0.4, min(2.5, 0.5 * (5 ** (op('null2')['h1:pinch_midpoint:distance']/0.06))))")
SPD = "(" + N_speed + ") if op('zz_mode')['mode'] < 0.5 else (" + D_speed + ")"

# 1) flag de fonte: 0=LOCAL(Kanye) 1=SPOTIFY ; default LOCAL
src = op('/project1/zz_source')
if not src:
    src = p1.create(td.constantCHOP, 'zz_source'); src.nodeX=-700; src.nodeY=100
src.par.name0 = 'source'; src.par.value0 = 0

# 2) tecla O -> alterna fonte
k = op('/project1/zz_okey')
if not k:
    k = p1.create(td.keyboardinCHOP, 'zz_okey'); k.nodeX=-700; k.nodeY=200
k.par.keys = 'o'; k.par.active = True
oe = op('/project1/zz_okey_exec')
if not oe:
    oe = p1.create(td.chopexecuteDAT, 'zz_okey_exec'); oe.nodeX=-700; oe.nodeY=300
oe.text = ("def onValueChange(channel, sampleIndex, val, prev):\n"
           "    if channel.name == 'ko' and val >= 0.5 and (prev is None or prev < 0.5):\n"
           "        s = op('/project1/zz_source')\n"
           "        s.par.value0 = 0 if s.par.value0.eval() >= 0.5 else 1\n"
           "    return\n")
ts(oe, 'chop', 'zz_okey'); ts(oe, 'valuechange', True); ts(oe, 'active', True)

# 3) fonte tocando = arquivo Kanye sempre pronto (speed por mao)
zt = op('/project1/zz_audiotest')
zt.par.play = True
zt.par.speed.mode = EXPR; zt.par.speed.expr = SPD
# varispeed do spotify usa zz_speed_ctrl (mesma expr de mao)
sc = op('/project1/zz_speed_ctrl')
sc.par.value0.mode = EXPR; sc.par.value0.expr = SPD

# 4) switch de AUDIO (saida): LOCAL=zz_audiotest / SPOTIFY=zz_vs -> zz_filter
asw = op('/project1/zz_src_sw')
if not asw:
    asw = p1.create(td.switchCHOP, 'zz_src_sw'); asw.nodeX=-250; asw.nodeY=-100
asw.inputConnectors[0].connect(zt)
asw.inputConnectors[1].connect(op('/project1/zz_vs'))
asw.par.index.mode = EXPR; asw.par.index.expr = "op('zz_source')['source']"
op('/project1/zz_filter').inputConnectors[0].connect(asw)

# 5) switch do VISUALIZER: mesma fonte -> mono (suave) -> audiospect (sem quadradinhos)
vsw = op('/project1/zz_vis_sw')
if not vsw:
    vsw = p1.create(td.switchCHOP, 'zz_vis_sw'); vsw.nodeX=-250; vsw.nodeY=120
vsw.inputConnectors[0].connect(zt)
vsw.inputConnectors[1].connect(op('/project1/zz_vs'))
vsw.par.index.mode = EXPR; vsw.par.index.expr = "op('zz_source')['source']"
mono = op('/project1/zz_mono')
mono.inputConnectors[0].connect(vsw)   # mono le a fonte selecionada (suave)
op('/project1/audiospect1').inputConnectors[0].connect(mono)

# 6) indicador na tela: LOCAL/SPOTIFY + DJ/NORMAL (texto, verde no DJ)
tt = op('/project1/zz_modetext')
tt.par.text.mode = EXPR
tt.par.text.expr = ("('  SPOTIFY' if op('zz_source')['source']>0.5 else '  LOCAL') + "
                    "'   |   ' + ('DJ' if op('zz_mode')['mode']>0.5 else 'NORMAL')")
ts(tt, 'fontsizex', 38); ts(tt, 'alignx', 'left'); ts(tt, 'aligny', 'top')
for pn in ['fontcolorr','fontcolorg','fontcolorb']:
    try: tt.par[pn].mode = EXPR
    except Exception: pass
try:
    tt.par.fontcolorr.expr = "0.2 if op('zz_mode')['mode']>0.5 else 1.0"
    tt.par.fontcolorg.expr = "1.0"
    tt.par.fontcolorb.expr = "0.4 if op('zz_mode')['mode']>0.5 else 1.0"
except Exception: pass
for pn,v in [('bgcolora',0.0),('fontcolora',1.0)]:
    ts(tt, pn, v)

# 7) F1 = texto sobre camera+visualizer
view = op('/project1/zz_view')
view.inputConnectors[0].connect(tt)
view.inputConnectors[1].connect(op('/project1/zz_mix'))
w = op('/project1/win_fullscreen')
w.par.winop = 'zz_view'
for pn in ['setperform','winopen']:
    if hasattr(w.par, pn):
        try: w.par[pn].pulse()
        except Exception: pass

# default LOCAL
src.par.value0 = 0

out['source'] = src['source'].eval()
out['asw_index'] = asw.par.index.eval()
out['vis_index'] = vsw.par.index.eval()
out['mono_chans'] = mono.numChans
out['audiospect_chans'] = op('/project1/audiospect1').numChans
out['filter_in'] = [c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]
out['text'] = tt.par.text.eval()
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('SRC'+json.dumps(out))
