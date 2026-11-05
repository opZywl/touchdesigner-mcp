import td, json
out={}
# remover restos do teclado (agora eh por mao) + hpf orfao
removed=[]
for nm in ['zz_keys','zz_lpf_ctrl','zz_vol_ctrl','zz_hpf']:
    o=op('/project1/'+nm)
    if o:
        try: o.destroy(); removed.append(nm)
        except Exception: pass
out['removed']=removed
# confirmar cadeia
out['lpf_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]
out['vs_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_vs').inputs]
out['out_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_audioout').inputs]
# salvar
try:
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
# gravador pro teste (maos + speed)
r=op('/project1/zz_rec_test')
if r: r.destroy()
r=p1=op('/project1').create(td.trailCHOP,'zz_rec_test'); r.nodeX=-200;r.nodeY=-950
# merge null2 + zz_speed_ctrl? trail aceita 1 input. uso null2 (deteccao) e leio speed separado
r.inputConnectors[0].connect(op('/project1/null2'))
try: r.par.wlength=40; r.par.wlengthunit='seconds'
except Exception: pass
r2=op('/project1/zz_rec_speed')
if r2: r2.destroy()
r2=op('/project1').create(td.trailCHOP,'zz_rec_speed'); r2.nodeX=-200;r2.nodeY=-1050
r2.inputConnectors[0].connect(op('/project1/zz_speed_ctrl'))
try: r2.par.wlength=40; r2.par.wlengthunit='seconds'
except Exception: pass
out['rec']='ok'
print('CSR'+json.dumps(out))
