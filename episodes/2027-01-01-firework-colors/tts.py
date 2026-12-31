import sherpa_onnx as s, json
D='/home/user/tts/'
def zh():
    t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=s.OfflineTtsVitsModelConfig(model=D+'zh/model.onnx',lexicon=D+'zh/lexicon.txt',tokens=D+'zh/tokens.txt'),num_threads=4),rule_fsts=','.join(D+f'zh/{x}.fst' for x in('phone','date','number'))))
    m=json.load(open(D+'zh/map.json')); m={v:k for k,v in m.items()} if False else m
    return lambda x,speed=1.0:t.generate(''.join(m.get(c,c) for c in x),speed=speed)
def en(sid):
    d=D+'en/'
    m=s.OfflineTtsSupertonicModelConfig(*[d+f for f in('duration_predictor.onnx','text_encoder.onnx','vector_estimator.onnx','vocoder.onnx','tts.json','unicode_indexer.bin','voice.bin')])
    t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m,num_threads=4)))
    def g(x,speed=1.0):
        c=s.GenerationConfig(); c.sid=sid; c.speed=speed; c.num_steps=16; c.extra={'lang':'en'}
        return t.generate(x,c)
    return g
