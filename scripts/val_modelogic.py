n=op('/project1/zz_modetext')
src=''
try:
    if n.par.text.mode.name!='CONSTANT':
        src=n.par.text.expr
except Exception as e:
    src='EXPRERR:'+str(e)
inputs=[c.path for c in n.inputs] if hasattr(n,'inputs') else []
cand=['/project1/zz_modetext_build','/project1/zz_modetext_src','/project1/zz_mode']
found={}
for p in cand:
    x=op(p)
    if x is not None:
        try:
            found[p]=x.text[:400]
        except Exception:
            found[p]='<no .text>'
blob='MODELOGIC'
import json
print(blob+json.dumps({'text_mode':n.par.text.mode.name,'expr':src[:400],'inputs':inputs,'cand':found}))
