import json
o={}
op('/project1/zz_calib').par.value0=0.08
oe=op('/project1/zz_okey_exec'); t=oe.text
old="        op('/project1/zz_calib').par.value0 = float(op('zz_hands')['left_pinch'])"
new="        if op('zz_hands')['left_active']>0.5: op('/project1/zz_calib').par.value0 = float(op('zz_hands')['left_pinch'])"
if old in t:
    oe.text=t.replace(old,new); o['guarded']=True
else:
    o['guarded']='not_found'
o['neutral']=round(op('/project1/zz_calib')['neutral'].eval(),3)
o['kc_has_guard']=('left_active' in oe.text)
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('FC'+json.dumps(o))
