import re,base64,json,sys
R='/tmp/tts/'
for pk,out in (('zh','zh'),('multi','en')):
    s=open(f'{R}{pk}/package/voice.js',encoding='utf8').read()
    j=json.loads(s[s.index('{'):s.rindex('}')+1])
    if pk=='multi': print(j['config'],j['generation'],j['license'])
    for n,f in j['files'].items():
        b=b''
        for p in f['parts']:
            m=re.match(r'@3sln/donki-lle-voice-([\w-]+)@0.1.1/(c/\d+\.js)$',p)
            t=open(f'{R}{m[1]}/package/{m[2]}').read()
            b+=base64.b64decode(re.search(r'"([^"]*)"',t)[1])
        assert len(b)==f['size'],(n,len(b))
        open(f'/home/user/tts/{out}/{n}','wb').write(b)
    json.dump(j['textMap'] if 'textMap' in j else {},open(f'/home/user/tts/{out}/map.json','w'))
