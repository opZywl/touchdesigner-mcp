res = {}
p1 = op('/project1')

# method A: import td module and use class
try:
    import td as _td
    res['import_td'] = 'ok'
    res['has_trailCHOP'] = hasattr(_td, 'trailCHOP')
except Exception as e:
    res['import_td'] = 'ERR:'+repr(e)

# method B: create via class from td
try:
    import td as _td
    t = p1.create(_td.trailCHOP, 'zz_probe_trail')
    res['create_via_td_class'] = t.path
except Exception as e:
    res['create_via_td_class'] = 'ERR:'+repr(e)

# method C: create via string
if not op('/project1/zz_probe_trail'):
    try:
        t = p1.create('trailCHOP', 'zz_probe_trail')
        res['create_via_string'] = t.path
    except Exception as e:
        res['create_via_string'] = 'ERR:'+repr(e)

print('PROBE'+__import__('json').dumps(res))
