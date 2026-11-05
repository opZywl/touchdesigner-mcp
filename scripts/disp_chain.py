import json
out={}
def s(v):
    try: return str(v)
    except Exception: return '?'
w=op('/project1/win_fullscreen')
if w:
    out['win_pars']={}
    for pn in ['winop','operator','size','justifyh','justifyv','borders','fullscreen']:
        if hasattr(w.par,pn):
            pg=w.par[pn]
            out['win_pars'][pn]= ('EXPR:'+pg.expr if pg.mode.name=='EXPRESSION' else s(pg.eval()))
zmix=op('/project1/zz_mix')
if zmix:
    out['zz_mix_type']=zmix.type
    out['zz_mix_inputs']=[c.path for c in zmix.inputs]
    out['zz_mix_res']=[zmix.width, zmix.height]
    for pn in ['operand','prefit','fixedlayers','resolutionw','resolutionh','outputresolution']:
        if hasattr(zmix.par,pn): out['zz_mix_'+pn]=s(zmix.par[pn].eval())
print('DC'+json.dumps(out))
