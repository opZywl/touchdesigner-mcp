import json
log = []
def L(m): log.append(str(m))

# 1) Silenciar meu atalho (zz) que tocava sem os controles
zo = op('/project1/zz_audioout')
if zo:
    try: zo.par.active = False; L('zz_audioout active=False (atalho silenciado)')
    except Exception as e: L('zz_audioout err '+repr(e))
zt = op('/project1/zz_audiotest')
if zt:
    try: zt.par.play = False; L('zz_audiotest play=False')
    except Exception as e: L('zz_audiotest err '+repr(e))

# 2) Religar a saida original (ja tem volume=null8.volume)
ad1 = op('/project1/audiodevout1')
if ad1:
    try: ad1.par.active = True; L('audiodevout1 active=True (saida original ON)')
    except Exception as e: L('audiodevout1 err '+repr(e))

# 3) Visualizer (audiospect1) le a musica controlada -> null7
asp = op('/project1/audiospect1'); n7 = op('/project1/null7')
if asp and n7:
    try:
        asp.inputConnectors[0].connect(n7); L('audiospect1 <- null7 (visualizer reage a musica controlada)')
    except Exception as e: L('audiospect connect err '+repr(e))

# 4) Confirmar a fiacao de expressao da cadeia original
dp = op('/project1/Dafpt_Punk___Technologic__Official_Audio_')
af2 = op('/project1/audiofilter2')
try: L('Dafpt.speed     = '+dp.par.speed.expr+'  (mode='+dp.par.speed.mode.name+')')
except Exception as e: L('dp err '+repr(e))
try: L('audiofilter2.cut= '+af2.par.cutofffrequency.expr+'  (mode='+af2.par.cutofffrequency.mode.name+')')
except Exception as e: L('af2 err '+repr(e))
try: L('audiodevout1.vol= '+ad1.par.volume.expr+'  (mode='+ad1.par.volume.mode.name+')')
except Exception as e: L('ad1 err '+repr(e))

# 5) Estado atual (sem maos) de null8
n8 = op('/project1/null8')
if n8:
    L('null8 agora (sem maos): '+json.dumps([(c.name, round(c.eval(),4)) for c in n8.chans()]))

print('REWIRE_LOG\n' + '\n'.join(log))
