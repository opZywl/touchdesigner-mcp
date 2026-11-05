import json
out = {}
def safe(fn):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

def dump_pars(path):
    o = op(path)
    if not o: return 'MISSING'
    res = {'type': o.type, 'pars': {}}
    for pg in o.pars():
        try:
            if pg.mode.name != 'CONSTANT' or (pg.eval() not in (0,0.0,'',None,False)):
                res['pars'][pg.name] = {
                    'val': str(pg.eval())[:120],
                    'mode': pg.mode.name,
                    'expr': (pg.expr[:200] if pg.mode.name=='EXPRESSION' else ''),
                    'exportOp': (pg.exportOP.path if pg.mode.name=='EXPORT' and pg.exportOP else '')
                }
        except Exception as e:
            res['pars'][pg.name] = 'ERR:'+repr(e)
    # inputs
    res['inputs'] = [ (c.path if c else None) for c in (o.inputs if hasattr(o,'inputs') else []) ]
    return res

def dump_chans(path):
    o = op(path)
    if not o: return 'MISSING'
    try:
        return {'type': o.type, 'chans': [(ch.name, round(ch.eval(),5)) for ch in o.chans()], 'inputs':[(c.path if c else None) for c in o.inputs]}
    except Exception as e:
        return 'ERR:'+repr(e)

for p in ['/project1/Dafpt_Punk___Technologic__Official_Audio_',
          '/project1/zz_audiotest',
          '/project1/audiofilter2',
          '/project1/zz_audioout',
          '/project1/audiodevout1',
          '/project1/audiospect1']:
    out[p.split('/')[-1]] = safe(lambda p=p: dump_pars(p))

for p in ['/project1/h1indexpos','/project1/h1thumbpos','/project1/math49','/project1/math50',
          '/project1/merge3','/project1/popto1','/project1/null7','/project1/null8','/project1/null9',
          '/project1/envelope1','/project1/resample1','/project1/constant1']:
    out['CHAN:'+p.split('/')[-1]] = safe(lambda p=p: dump_chans(p))

print('JSONSTART'+json.dumps(out)+'JSONEND')
