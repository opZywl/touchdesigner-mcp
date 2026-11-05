import td, json
o={}
p1=op('/project1')
EXPR=op('/project1/zz_ctrl').par.value0.mode
# flag de efeito (dist): default OFF
zf=op('/project1/zz_fx')
if not zf: zf=p1.create(td.constantCHOP,'zz_fx'); zf.nodeX=-700;zf.nodeY=600
zf.par.name0='dist'; zf.par.value0=0
# Math CHOP: gain pre-clamp (1=limpo / 3=drive). A distorcao acontece no clampoutput do audiodevout.
zd=op('/project1/zz_dist')
if not zd: zd=p1.create(td.mathCHOP,'zz_dist'); zd.nodeX=120;zd.nodeY=-100
zd.inputConnectors[0].connect(op('/project1/zz_filter'))
zd.par.gain.mode=EXPR; zd.par.gain.expr="3.0 if op('zz_fx')['dist']>0.5 else 1.0"
op('/project1/zz_audioout').inputConnectors[0].connect(zd)
# tecla D alterna a distorcao
k=op('/project1/zz_okey'); k.par.keys='o k b c d'
oe=op('/project1/zz_okey_exec'); t=oe.text
if 'kd' not in t:
    t=t.replace("    return","    elif nm == 'kd':\n        f=op('/project1/zz_fx'); f.par.value0 = 0 if f.par.value0.eval()>=0.5 else 1\n    return",1)
    oe.text=t
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
o['dist_flag']=zf['dist'].eval()
o['rms_filter']=rms('/project1/zz_filter')
o['rms_dist_off']=rms('/project1/zz_dist')
o['gain_now']=round(zd.par.gain.eval(),2)
o['keys']=k.par.keys.eval(); o['exec_has_kd']='kd' in oe.text
o['audioout_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_audioout').inputs]
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('DIST'+json.dumps(o))
