import td, json
o={}
p1=op('/project1')
EXPR=op('/project1/zz_ctrl').par.value0.mode
zc=op('/project1/zz_calib')
if not zc: zc=p1.create(td.constantCHOP,'zz_calib'); zc.nodeX=-700;zc.nodeY=-500
zc.par.name0='neutral'; zc.par.value0=0.08
# speed: centro 0.08 -> neutro calibravel
sp=op('/project1/zz_ctrl').par.value0
sp.expr=sp.expr.replace("['left_pinch']-0.08)", "['left_pinch']-op('zz_calib')['neutral'])")
o['speed_uses_calib']= 'zz_calib' in sp.expr
# tecla C calibra
k=op('/project1/zz_okey'); k.par.keys='o k b c'
oe=op('/project1/zz_okey_exec'); t=oe.text
if 'kc' not in t:
    t=t.replace("    return", "    elif nm == 'kc':\n        op('/project1/zz_calib').par.value0 = float(op('zz_hands')['left_pinch'])\n    return", 1)
    oe.text=t
o['exec_has_kc']= 'kc' in oe.text
o['keys']=k.par.keys.eval(); o['neutral']=zc['neutral'].eval()
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('CAL'+json.dumps(o))
