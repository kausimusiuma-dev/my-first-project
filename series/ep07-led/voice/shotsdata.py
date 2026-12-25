import json
sh=json.load(open('shots.json'))
out=[{'scene':s['scene'],'o':s['o'],'P':s['P'],'s':s['subs']} for s in sh]
open('../episode/shots-data.js','w').write('// Generated from ../script.txt by voice/build.py\nwindow.SHOTS='+json.dumps(out,ensure_ascii=False)+';\n')
print(len(out))
