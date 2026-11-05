import td, json
out={}
out['has_keyboardin']=hasattr(td,'keyboardinCHOP')
out['has_speed']=hasattr(td,'speedCHOP')
out['has_constant']=hasattr(td,'constantCHOP')
p1=op('/project1')
# keyboard in
k=op('/project1/zz_probe_keys')
if k: k.destroy()
k=p1.create(td.keyboardinCHOP,'zz_probe_keys'); k.nodeX=-700;k.nodeY=200
out['kb_pars']=[pg.name for pg in k.pars() if any(x in pg.name.lower() for x in ['key','active','output','toggle','press'])][:20]
# tentar setar keys
for cand in ['keys','key','keystocapture']:
    if hasattr(k.par,cand):
        try: setattr(k.par,cand,'uparrow downarrow leftarrow rightarrow space'); out['keys_par']=cand; break
        except Exception as e: out['keys_par_err_'+cand]=repr(e)[:50]
out['kb_chans']=[c.name for c in k.chans()][:12]
# speed chop params
s=op('/project1/zz_probe_speed')
if s: s.destroy()
s=p1.create(td.speedCHOP,'zz_probe_speed'); s.nodeX=-500;s.nodeY=200
out['speed_pars']=[pg.name for pg in s.pars() if any(x in pg.name.lower() for x in ['limit','reset','value','init','speed'])][:20]
k.destroy(); s.destroy()
print('PK'+json.dumps(out))
