cd /home/claude
python3 - <<'P'
import re
head=''.join(open('ep1/page.html').readlines()[:129]).replace('width=1920 height=1080','width=1080 height=1920').replace('const W=1920,H=1080','const W=1080,H=1920')
# icon(), tr(), leafy(), mtn() ... sit right after line 129
pg=open('ep1/page.html').read().split('\n');n=next(i for i,l in enumerate(pg) if 'new shots' in l)
extra='\n'.join(l for l in pg[129:n] if not l.startswith('function herdAnimals'))
s1=open('s1/scenes.js').read();s1=s1[:s1.index('const INK=')]
e=open('ep2/scenes.js').read().split('\n')
keep=('function blobs','function bigTree',' let limb'," P('M620"," P('M790"," P('M690"," limb("," let ps=[];for(let i=0;i<190"," if(fruit)for(let i=0;i<34",'const bt=','function palm','function bush'," if(fl)for(let i=0;i<n*3",'function flower','const GR=','function backM','const man=','const blink=','function giraffe'," for(let q of[-1,1]){P(`M${q*34} -150"," let F='M-80 -120",'function parrot')
e2='\n'.join(l for l in e[:45] if l.startswith(keep))
open('s2/page.html','w').write(head+extra+'\n'+s1+'\n'+e2+'\n'+open('s2/scenes.js').read())
r=open('ep1/render.py').read().replace('ep1/','s2/').replace('s2/an.json','ep1/an.json');open('s2/render.py','w').write(r)
P
