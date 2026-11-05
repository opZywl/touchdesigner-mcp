import td, json
out={}
out['audio_classes']=[x for x in dir(td) if 'audio' in x.lower()]
print('FC'+json.dumps(out))
