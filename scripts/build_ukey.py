import td, json
o={}
p1=op('/project1')
EXPR=op('/project1/zz_modetext').par.text.mode
# flag pra ocultar infos (default mostra)
zi=op('/project1/zz_infohide')
if not zi: zi=p1.create(td.constantCHOP,'zz_infohide'); zi.nodeX=-700;zi.nodeY=700
zi.par.name0='h'; zi.par.value0=0
# tecla U
k=op('/project1/zz_okey'); k.par.keys='o k b c d u'
oe=op('/project1/zz_okey_exec'); t=oe.text
if 'ku' not in t:
    t=t.replace("    return","    elif nm == 'ku':\n        h=op('/project1/zz_infohide'); h.par.value0 = 0 if h.par.value0.eval()>=0.5 else 1\n    return",1)
    oe.text=t
# texto: medidores so se nao ocultado
tt=op('/project1/zz_modetext')
tt.par.text.mode=EXPR
tt.par.text.expr=(
 '("  SPOTIFY" if op("zz_source")["source"]>0.5 else "  LOCAL") + "   |   " + '
 '("DJ" if op("zz_mode")["mode"]>0.5 else "NORMAL") + '
 '("" if op("zz_infohide")["h"]>0.5 else (chr(10) + "  speed "+str(round(op("zz_ctrl_lag")["speed"],2))+'
 '"x    freq "+str(int(op("zz_ctrl_lag")["freq"]))+"Hz    vol "+str(round(op("zz_ctrl_lag")["volume"],2))))'
)
# DIAGNOSTICO do speed
o['meter_speed']=round(op('/project1/zz_ctrl_lag')['speed'].eval(),3)
o['prelag_speed']=round(op('/project1/zz_ctrl')['speed'].eval(),3)
o['audiotest_speed_eval']=round(op('/project1/zz_audiotest').par.speed.eval(),3)
o['lag_chan_order']=[c.name for c in op('/project1/zz_ctrl_lag').chans()]
o['source']=op('/project1/zz_source')['source'].eval()
o['keys']=k.par.keys.eval(); o['exec_has_ku']='ku' in oe.text
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('UK'+json.dumps(o))
