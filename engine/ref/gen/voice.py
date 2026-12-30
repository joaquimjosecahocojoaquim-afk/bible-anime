import numpy as np, soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.int8.onnx','tts/voices-v1.0.bin')
# scene, text, pause after
L=[(0,"Genesis, chapter one.",1.3),(0,"In the beginning, God created the heavens and the earth.",1.5),
(1,"There was no sunrise. No shoreline. No birdsong.",.7),(1,"The earth was formless and empty.",.5),(1,"Darkness lay over the deep water,",.15),(1,"and the Spirit of God was hovering over its surface.",1.4),
(2,"Then God spoke.",.7),(2,"Let there be light.",1.0),(2,"And there was light.",1.0),(2,"God saw that the light was good.",.5),(2,"He separated it from the darkness, and named them day and night.",.6),(2,"Evening came, and then morning. The first day.",1.3),
(3,"On the second day, God parted the waters.",.5),(3,"Some stayed below. Some were lifted above.",.5),(3,"And between them He opened a wide expanse, and called it sky.",1.4),
(4,"On the third day, the waters below were gathered into one place,",.15),(4,"and dry ground rose into view.",.6),(4,"God called the land earth, and the waters seas.",.6),(4,"Then He told the land to grow.",.5),(4,"Grass came up. Plants full of seed.",.4),(4,"Trees heavy with fruit, each after its own kind.",1.4),
(5,"On the fourth day, God set lights in the sky.",.5),(5,"A greater light to rule the day.",.6),(5,"A lesser light to rule the night.",.5),(5,"And the stars also.",.7),(5,"They would mark the seasons, the days, and the years.",1.4),
(6,"On the fifth day, the waters filled with life.",.5),(6,"Great creatures moved through the deep,",.4),(6,"and birds flew across the open sky.",.6),(6,"God blessed them, and told them to multiply and fill the seas.",1.4),
(7,"On the sixth day, the land filled too.",.5),(7,"Livestock. Wild animals.",.4),(7,"Everything that creeps along the ground.",1.4),
(8,"Then God said, let us make man in our image.",.8),(8,"So God created human beings in His own image.",.4),(8,"Male and female, He created them.",.7),(8,"He blessed them, and gave them rule over every living thing,",.2),(8,"and the plants and the fruit to be their food.",1.4),
(9,"Then God looked at everything He had made.",.6),(9,"And this time, it was not only good.",.5),(9,"It was very good.",1.2),(9,"Evening came, and then morning. The sixth day.",1.5),
(10,"But the story isn't finished.",.5),(10,"What happened on the seventh day?",.5),(10,"That's next, in Genesis, chapter two.",4)]
SR=48000;from scipy.signal import resample_poly
t=1.6;out=[];parts=[]
for sc,x,p in L:
    a,sr=k.create(x,voice='bm_george',speed=.84,lang='en-gb');a=resample_poly(a,2,1)
    e=np.where(np.abs(a)>.01)[0];a=a[max(0,e[0]-900):e[-1]+3500];a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13
    out.append(dict(sc=sc,text=x,s=round(t,3),e=round(t+len(a)/SR,3)));parts.append((t,a));t+=len(a)/SR+p
m=np.zeros(int(t*SR)+SR)
for s,a in parts:i=int(s*SR);m[i:i+len(a)]+=a
sf.write('gen/voice.wav',m[:int(t*SR)],SR)
st=[0]
for n in range(1,11):
    i=next(j for j,l in enumerate(out) if l['sc']==n);g=out[i]['s']-out[i-1]['e'];st.append(round(out[i]['s']-min(.6,g*.45),3))
json.dump(dict(dur=t,frames=int(t*30),lines=out,st=st),open('gen/t.json','w'));print(t,int(t*30),st)
