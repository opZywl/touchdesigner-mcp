import json
out = {}

# callback: gestos DISTINTOS por modo (sem toggle) — Victory=DJ, Thumb_Up=Normal
CB = """# Victory = MODO DJ | Thumb Up = MODO NORMAL (gestos distintos, sem alternancia)
def onValueChange(channel, sampleIndex, val, prev):
\tif val < 0.5:
\t\treturn
\tzm = op('/project1/zz_mode')
\tif channel.name in ('h1:Victory', 'h2:Victory'):
\t\tzm.par.value0 = 1
\telif channel.name in ('h1:Thumb_Up', 'h2:Thumb_Up'):
\t\tzm.par.value0 = 0
\treturn
"""
ge = op('/project1/zz_gesture_exec')
ge.text = CB
out['ge_text_set'] = True
out['ge_active'] = str(ge.par.active.eval())

# display: hints dos dois gestos
tt = op('/project1/zz_modetext')
tt.par.text.expr = ("'  ✌ MODO DJ      (\U0001F44d Thumb Up = Normal)' if op('zz_mode')['mode'] > 0.5 "
                    "else '  MODO NORMAL      (✌ Victory = DJ)'")
out['text_mode0'] = (lambda: (op('/project1/zz_mode').par.__setattr__('value0',0), tt.par.text.eval())[1])()
out['text_mode1'] = (lambda: (op('/project1/zz_mode').par.__setattr__('value0',1), tt.par.text.eval())[1])()
op('/project1/zz_mode').par.value0 = 0  # volta pra NORMAL
out['mode_now'] = op('/project1/zz_mode')['mode'].eval()
print('UG'+json.dumps(out))
