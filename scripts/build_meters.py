import json
o={}
EXPR=op('/project1/zz_modetext').par.text.mode
tt=op('/project1/zz_modetext')
tt.par.text.mode=EXPR
tt.par.text.expr=(
 '("  SPOTIFY" if op("zz_source")["source"]>0.5 else "  LOCAL") + "   |   " + '
 '("DJ" if op("zz_mode")["mode"]>0.5 else "NORMAL") + chr(10) + '
 '"  speed " + str(round(op("zz_ctrl_lag")["speed"],2)) + "x    freq " + '
 'str(int(op("zz_ctrl_lag")["freq"])) + "Hz    vol " + str(round(op("zz_ctrl_lag")["volume"],2))'
)
o['text_now']=tt.par.text.eval()
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('MET'+json.dumps(o))
