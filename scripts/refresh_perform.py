import json
out={}
w=op('/project1/win_fullscreen')
out['winop']=str(w.par.winop.eval())
# garantir que aponta pro zz_view
w.par.winop='zz_view'
# pulsar setperform/winopen pra recarregar
for pn in ['setperform','winopen']:
    if hasattr(w.par,pn):
        try: w.par[pn].pulse(); out[pn]='pulsed'
        except Exception as e: out[pn]='ERR:'+repr(e)[:30]
# confirmar conteudo do zz_view
def stats(p):
    o=op(p); a=o.numpyArray()
    return {'mean':round(float(a.mean()),3),'std':round(float(a.std()),3)} if a is not None else 'none'
out['zz_view']=stats('/project1/zz_view')
out['zz_ball_op']=stats('/project1/zz_ball_op')
out['ball_opacity']=round(op('/project1/zz_ball_op').par.opacity.eval(),3)
out['win_pars']=[pg.name for pg in w.pars() if any(k in pg.name.lower() for k in ['perform','open','op','active'])][:10]
print('RP'+json.dumps(out))
