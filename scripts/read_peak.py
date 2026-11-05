import json
def maxes(path, names):
    o = op(path)
    if not o: return {'ERR':'missing '+path}
    try:
        a = o.numpyArray()
    except Exception as e:
        return {'ERR':repr(e)}
    chs = [c.name for c in o.chans()]
    res = {}
    for nm in names:
        if nm in chs:
            row = chs.index(nm)
            res[nm] = round(float(a[row].max()), 4)
    res['_samples'] = int(a.shape[1]) if a is not None else 0
    return res

out = {}
out['hands'] = maxes('/project1/zz_rec_in',
    ['h1:hand_active','h2:hand_active','h1:pinch_midpoint:distance','h2:pinch_midpoint:distance','hand_distance'])
out['controls'] = maxes('/project1/zz_rec_n8', ['speed','freq','volume'])
print('READ'+json.dumps(out))
