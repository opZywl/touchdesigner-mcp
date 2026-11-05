import td, json
o={}
r=op('/project1/zz_rec_bleed')
if r: r.destroy()
r=op('/project1').create(td.trailCHOP,'zz_rec_bleed'); r.nodeX=-200;r.nodeY=-1100
r.inputConnectors[0].connect(op('/project1/null2'))
try: r.par.wlength=40; r.par.wlengthunit='seconds'
except Exception: pass
o['rec']='ok'
o['chans']=[c.name for c in op('/project1/null2').chans() if 'active' in c.name or 'Leftness' in c.name or 'Rightness' in c.name or 'pinch_midpoint:distance' in c.name]
print('BR'+json.dumps(o))
