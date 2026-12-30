import json,soundfile as sf,numpy as np
T=json.load(open('gen/t.json'))['lines'];v,_=sf.read('gen/voice.wav');SR=48000
P=[(6,0,1.4,.6),(7,0,0,1.1),(8,0,0,2.2),(27,1,0,.5),(28,1,0,1.5),(34,2,1.2,1.3),(35,3,0,1.6),(38,4,0,.5),(39,4,0,.45),(40,4,0,3.2)]
t=0;out=[];pp=[]
for i,s,a,b in P:
    l=T[i];x=v[int(l['s']*SR):int(l['e']*SR)];t+=a;out.append(dict(sc=s,s=round(t,3),e=round(t+len(x)/SR,3),text=l['text']));pp.append((t,x));t+=len(x)/SR+b
m=np.zeros(int(t*SR)+9)
for s,x in pp:i=int(s*SR);m[i:i+len(x)]+=x
sf.write('an/voice.wav',m,SR);st=[0]
for n in(1,2,3,4):
    i=next(j for j,l in enumerate(out) if l['sc']==n);st.append(round(out[i-1]['e']+(out[i]['s']-out[i-1]['e'])*.62 if n not in(2,) else out[i]['s']-1.5,3))
json.dump(dict(dur=t,frames=int(t*30),lines=out,st=st),open('an/t.json','w'));print(t,st);[print(i,l) for i,l in enumerate(out)]
