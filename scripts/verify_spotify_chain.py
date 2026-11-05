import td, json
out={}
def inp(p):
    o=op(p); return [c.path.split('/project1/')[-1] for c in o.inputs] if o else 'MISSING'
out['hpf_in']=inp('/project1/zz_hpf')
out['lpf_in']=inp('/project1/zz_filter')
out['out_in']=inp('/project1/zz_audioout')
out['spect_in']=inp('/project1/audiospect1')
# exprs
out['hpf_expr']=op('/project1/zz_hpf').par.cutofffrequency.expr[:70]
out['lpf_expr']=op('/project1/zz_filter').par.cutofffrequency.expr[:70]
out['vol_expr']=op('/project1/zz_audioout').par.volume.expr[:70]
# eval agora (sem maos)
out['hpf_now']=round(op('/project1/zz_hpf').par.cutofffrequency.eval(),0)
out['lpf_now']=round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
out['vol_now']=round(op('/project1/zz_audioout').par.volume.eval(),2)
# hand channels agora
n2=op('/project1/null2')
out['hands_now']={c.name:round(c.eval(),3) for c in n2.chans() if c.name in ('h1:hand_active','h2:hand_active','h1:pinch_midpoint:distance','h2:pinch_midpoint:distance')}
# recorder nas maos
r=op('/project1/zz_rec_hands')
if r: r.destroy()
r=op('/project1').create(td.trailCHOP,'zz_rec_hands'); r.nodeX=-200;r.nodeY=-900
r.inputConnectors[0].connect(n2)
try: r.par.wlength=40; r.par.wlengthunit='seconds'
except Exception: pass
out['rec']='ok'
print('VS'+json.dumps(out))
