import json
out = {}
def safe(fn):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

ml = op('/project1/midline')
if ml:
    out['midline_children'] = safe(lambda: [(c.name, c.type) for c in ml.children])

def dump_chans(path):
    o = op(path)
    if not o: return 'MISSING'
    try:
        return {'type': o.type, 'chans': [(ch.name, round(ch.eval(),5)) for ch in o.chans()],
                'inputs':[(c.path if c else None) for c in o.inputs]}
    except Exception as e:
        return 'ERR:'+repr(e)

def dump_pars(path):
    o = op(path)
    if not o: return 'MISSING'
    res = {'type': o.type, 'pars': {}, 'inputs':[(c.path if c else None) for c in (o.inputs if hasattr(o,'inputs') else [])]}
    for pg in o.pars():
        try:
            if pg.mode.name == 'EXPRESSION':
                res['pars'][pg.name] = 'EXPR:'+pg.expr[:160]
            elif pg.mode.name == 'EXPORT':
                res['pars'][pg.name] = 'EXPORT:'+(pg.exportOP.path if pg.exportOP else '?')
            else:
                v = pg.eval()
                if v not in (0,0.0,'',None,False,'*'):
                    res['pars'][pg.name] = str(v)[:80]
        except Exception as e:
            res['pars'][pg.name] = 'ERR:'+repr(e)
    return res

# Controls CHOP inside midline
out['midline_Controls'] = safe(lambda: dump_chans('/project1/midline/Controls'))
# any math/expression chops in midline that compute speed/freq/volume
if ml:
    for c in ml.children:
        if c.type in ('math','expression','logic','merge','select','null','constant','limit','lag','filter','speed'):
            out['ML:'+c.name] = safe(lambda c=c: dump_pars(c.path))

print('JSONSTART'+json.dumps(out)+'JSONEND')
