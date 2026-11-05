import json
out = {}
def safe(fn):
    try: return fn()
    except Exception as e: return 'ERR:'+repr(e)

# midline/in1 channels (do hand channels arrive?)
i1 = op('/project1/midline/in1')
if i1:
    out['in1_chans'] = safe(lambda: [(ch.name, round(ch.eval(),5)) for ch in i1.chans()])
    out['in1_inputs'] = safe(lambda: [(c.path if c else None) for c in i1.inputs])

# what connects into /project1/midline at project1 level
ml = op('/project1/midline')
if ml:
    out['midline_inputs'] = safe(lambda: [(c.path if c else None) for c in ml.inputs])

# Dafpt_Punk live output level + null7
dp = op('/project1/Dafpt_Punk___Technologic__Official_Audio_')
if dp:
    out['daftpunk_speed_now'] = safe(lambda: round(dp.par.speed.eval(),4))
    out['daftpunk_chans'] = safe(lambda: [(ch.name, round(ch.eval(),5)) for ch in dp.chans()][:4])
n7 = op('/project1/null7')
if n7:
    out['null7_now'] = safe(lambda: [(ch.name, round(ch.eval(),5)) for ch in n7.chans()])

# zz path status
zo = op('/project1/zz_audioout')
if zo:
    out['zz_audioout_active'] = safe(lambda: zo.par.active.eval())
zt = op('/project1/zz_audiotest')
if zt:
    out['zz_audiotest_speed'] = safe(lambda: zt.par.speed.eval())
asp = op('/project1/audiospect1')
if asp:
    out['audiospect1_input'] = safe(lambda: [(c.path if c else None) for c in asp.inputs])

print('JSONSTART'+json.dumps(out)+'JSONEND')
