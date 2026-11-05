import td, json
out={}
p1=op('/project1')
k=op('/project1/zz_probe_keys'); 
if k: k.destroy()
k=p1.create(td.keyboardinCHOP,'zz_probe_keys'); k.nodeX=-700;k.nodeY=200
res={}
for trial in ['up down left right space','arrowup arrowdown','a z s x space']:
    k.par.keys=trial
    res[trial]=[c.name for c in k.chans()]
out['keys_trials']=res
k.destroy()
s=p1.create(td.speedCHOP,'zz_probe_speed2'); 
out['speed_all_pars']=[pg.name for pg in s.pars()]
s.destroy()
print('PK2'+json.dumps(out))
