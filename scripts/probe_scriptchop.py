import td, json
out={}
p1=op('/project1')
s=op('/project1/zz_vs')
if s: s.destroy()
s=p1.create(td.scriptCHOP,'zz_vs'); s.nodeX=-450; s.nodeY=-100
# qual o DAT de callbacks?
out['has_callbacks_par']=hasattr(s.par,'callbacks')
cb=None
if hasattr(s.par,'callbacks'):
    try: cb=s.par.callbacks.eval()
    except Exception: cb=None
out['callbacks_val']=str(cb)
# filhos docked (callbacks DAT)
out['docked']=[ (c.name,c.type) for c in s.children ] if hasattr(s,'children') else 'n/a'
# achar DAT de callbacks no parent
out['siblings_dat']=[ (c.name,c.type) for c in p1.children if c.name.startswith('zz_vs') ]
out['rate']=s.rate
print('PSC'+json.dumps(out))
