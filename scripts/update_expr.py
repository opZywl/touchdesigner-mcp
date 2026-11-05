import json
log = {}

spd = "1.0 if op('null2')['h1:hand_active'] < 0.5 else max(0.25, op('null8')['speed'])"
frq = "22000 if op('null2')['h2:hand_active'] < 0.5 else max(400, op('null8')['freq'])"
vol = "max(0.2, min(1.5, op('null8')['volume'])) if (op('null2')['h1:hand_active'] > 0.5 and op('null2')['h2:hand_active'] > 0.5) else 0.9"

dp = op('/project1/Dafpt_Punk___Technologic__Official_Audio_')
af = op('/project1/audiofilter2')
ad = op('/project1/audiodevout1')

try:
    dp.par.speed.expr = spd; log['speed_expr'] = dp.par.speed.expr; log['speed_mode'] = dp.par.speed.mode.name
except Exception as e: log['speed_err'] = repr(e)
try:
    af.par.cutofffrequency.expr = frq; log['freq_expr'] = af.par.cutofffrequency.expr; log['freq_mode'] = af.par.cutofffrequency.mode.name
except Exception as e: log['freq_err'] = repr(e)
try:
    ad.par.volume.expr = vol; log['vol_expr'] = ad.par.volume.expr; log['vol_mode'] = ad.par.volume.mode.name
except Exception as e: log['vol_err'] = repr(e)

# valores atuais (sem maos) — devem virar speed~1, freq~22000, vol~0.9
log['eval_now'] = {
    'speed': round(dp.par.speed.eval(), 3),
    'freq':  round(af.par.cutofffrequency.eval(), 1),
    'volume':round(ad.par.volume.eval(), 3),
}
print('UPD'+json.dumps(log))
