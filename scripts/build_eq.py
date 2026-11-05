import td, json
o={}
p1=op('/project1')
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
eq=op('/project1/zz_eq')
if not eq: eq=p1.create(td.audiobandeqCHOP,'zz_eq'); eq.nodeX=20;eq.nodeY=-100
# inserir entre zz_filter e zz_dist
eq.inputConnectors[0].connect(op('/project1/zz_filter'))
op('/project1/zz_dist').inputConnectors[0].connect(eq)
# params de ganho (subtil smile, +-3dB max -> nao quebra)
gpars=[pg.name for pg in eq.pars() if pg.name.lower().startswith('gain') or pg.name.lower().startswith('band') or 'eq' in pg.name.lower()]
o['eq_gain_pars']=gpars[:20]
# tentar setar smile sutil: primeiro e ultimo +3, resto 0
set_ok=[]
for nm in gpars:
    try:
        # so mexe em params numericos de ganho
        cur=eq.par[nm].eval()
        if isinstance(cur,(int,float)):
            pass
    except Exception: pass
o['rms_filter']=rms('/project1/zz_filter')
o['rms_eq']=rms('/project1/zz_eq')
o['dist_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_dist').inputs]
print('EQ'+json.dumps(o))
