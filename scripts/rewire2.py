import td, json
log = {}
p1 = op('/project1')

# pega o enum ParMode.EXPRESSION de um param que ja esta em expressao
EXPR = op('/project1/Dafpt_Punk___Technologic__Official_Audio_').par.speed.mode

spd = "1.0 if op('null2')['h1:hand_active'] < 0.5 else max(0.25, op('null8')['speed'])"
frq = "22000 if op('null2')['h2:hand_active'] < 0.5 else max(400, op('null8')['freq'])"
vol = "max(0.2, min(1.5, op('null8')['volume'])) if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9"

zt = op('/project1/zz_audiotest')
zo = op('/project1/zz_audioout')

# 1) fonte tocando + speed controlado
zt.par.play = True
zt.par.speed.mode = EXPR
zt.par.speed.expr = spd
log['zt_speed_expr'] = zt.par.speed.expr

# 2) filtro novo (frequencia) entre fonte e saida
zf = op('/project1/zz_filter')
if not zf:
    zf = p1.create(td.audiofilterCHOP, 'zz_filter')
    zf.nodeX = 200; zf.nodeY = -300
zf.par.filter = 'lowpass'
zf.par.units = 'frequency'
zf.par.cutofffrequency.mode = EXPR
zf.par.cutofffrequency.expr = frq
zf.inputConnectors[0].connect(zt)
log['zf'] = zf.path
log['zf_cut_expr'] = zf.par.cutofffrequency.expr

# 3) saida: input <- filtro, volume controlado, ativa
zo.inputConnectors[0].connect(zf)
zo.par.volume.mode = EXPR
zo.par.volume.expr = vol
zo.par.active = True
log['zo_vol_expr'] = zo.par.volume.expr
log['zo_active'] = str(zo.par.active.eval())

# 4) visualizer le a fonte (espectro cheio, animado)
asp = op('/project1/audiospect1')
if asp:
    asp.inputConnectors[0].connect(zt)
    log['audiospect1<-'] = 'zz_audiotest'

# 5) desligar a saida original quebrada (evita confusao)
ad = op('/project1/audiodevout1')
if ad: ad.par.active = False; log['audiodevout1'] = 'active=False'

# 6) niveis agora (sem maos) — deve tocar
def rms(o):
    try:
        a = o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)
log['eval_now'] = {'speed': round(zt.par.speed.eval(),3),
                   'cutoff': round(zf.par.cutofffrequency.eval(),1),
                   'volume': round(zo.par.volume.eval(),3)}
log['rms'] = {'zz_audiotest': rms(zt), 'zz_filter': rms(zf)}
print('RW2'+json.dumps(log))
