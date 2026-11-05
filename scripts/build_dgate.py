import json
o={}
zd=op('/project1/zz_dist')
# distorcao so atua se D ligado E tiver mao na tela (esq OU dir ativa)
zd.par.gain.expr=("3.0 if (op('zz_fx')['dist']>0.5 and "
                  "(op('zz_hands')['left_active']>0.5 or op('zz_hands')['right_active']>0.5)) else 1.0")
# verificar a trava: forco D=on e, sem maos, o gain deve ser 1.0 (limpo)
orig=op('/project1/zz_fx').par.value0.eval()
op('/project1/zz_fx').par.value0=1
o['gain_D_on_sem_maos']=round(zd.par.gain.eval(),2)
op('/project1/zz_fx').par.value0=orig
o['gain_atual']=round(zd.par.gain.eval(),2)
o['dist_flag']=op('/project1/zz_fx')['dist'].eval()
o['expr_ok']= 'left_active' in zd.par.gain.expr
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('DG'+json.dumps(o))
