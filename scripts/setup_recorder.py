import td, json
p1 = op('/project1')
log = {}

# limpar probes/recs antigos
for nm in ['zz_probe_trail','zz_rec_in','zz_rec_n8']:
    o = op('/project1/'+nm)
    if o: o.destroy()

def mk(name, srcpath, x, y):
    src = op(srcpath)
    rec = p1.create(td.trailCHOP, name)
    rec.nodeX = x; rec.nodeY = y
    rec.inputConnectors[0].connect(src)
    # janela 90s
    try: rec.par.wlength = 90
    except Exception as e: log[name+'_wl']='ERR:'+repr(e)
    try: rec.par.wlengthunit = 'seconds'
    except Exception as e:
        try: rec.par.wlengthunit = 2
        except Exception as e2: log[name+'_unit']='ERR:'+repr(e2)
    return rec

r1 = mk('zz_rec_in', '/project1/midline/in1', -200, -500)
r2 = mk('zz_rec_n8', '/project1/null8', -200, -650)
log['rec_in'] = r1.path
log['rec_n8'] = r2.path
log['in_chans'] = [c.name for c in r1.chans()][:6]
log['n8_chans'] = [c.name for c in r2.chans()]
log['wl_in'] = r1.par.wlength.eval()
log['unit_in'] = r1.par.wlengthunit.eval()
print('REC'+json.dumps(log))
