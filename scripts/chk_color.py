import json
out={}
b=op('/project1/zz_ball'); zm=op('/project1/zz_mode')
def col():
    return [round(b.par.fillcolorr.eval(),2),round(b.par.fillcolorg.eval(),2),round(b.par.fillcolorb.eval(),2)]
res={}
for t,nm in [(0,'normal_vermelho'),(1,'dj_verde'),(2,'next_azul'),(3,'prev_roxo')]:
    zm.store('flash_type',t)
    res[nm]=col()
zm.store('flash_type',0)
out['cores']=res
print('CK'+json.dumps(out))
