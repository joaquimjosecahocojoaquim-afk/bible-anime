src=open('an/music.py').read()
i=src.index("ch(0,b,[38,50,57,64]")
exec(src[:i].replace("an/","ep1/"))
END=T['dur'];LT=S(8)-.35
import re
# dark intro
ch(0,T["st"][1],[38,50,57],.05,.5);m=(T['st'][1]+S(5))/2
ch(T['st'][1],m-T['st'][1],Dm[:4],.06,.6);ch(m,S(5)-m,Bb,.06,.6);ch(S(5),LT-S(5),[45,52,57,62,64],.06,.8)
b=S(7);LT=L[7]['e']+.75
noise(LT-1.8,1.8,300,6000,.16,lambda u:u**4);kick(LT,.6);noise(LT,2.4,200,5000,.2,lambda u:np.exp(-u*6))
for j,q in enumerate([74,81,86]):add(dry,1.2+j*.18,bell(q,4),.08,-.3+.3*j)
sq=[D,A,Bm,G,D,A,G,A];t=LT+.02;k=0;d=4.0
calm=lambda t:T['st'][8]<t<S(35)or t>S(41)or S(23)-.5<t<S(25)
while t<END-6:
    q=calm(t);ch(t,d,sq[k%8],.055 if q else .07,.8 if q else 1.05)
    c=[n+12 for n in sq[k%8][1:]];s=d/12
    for j in range(12):
        if q and j%2:continue
        add(dry,t+j*s,bell(c[[0,2,3,1,2,3,0,2,3,1,3,2][j]%len(c)]+(12 if j in(2,5,8,10)else 0),1.8),(.045 if j%3 else .065),-.5+.09*j)
    if not q:kick(t,.2);kick(t+d/2,.12)
    t+=d;k+=1
ch(t,END-t+1,D,.06,.8)
def whsh(t0,g=.2,d=.6):noise(t0-d*.4,d,400,7000,g,lambda u:np.sin(np.pi*u)**2)
SHT=[60.85,S(18)-.25,S(20)-.25,85.09,S(25)-.25,103.55,S(29)-.25,120.68,S(31)-.12,S(32)-.15,S(36)-.25,S(37)-.1]
for x in SHT:whsh(x,.13)
whsh(S(10)+.6,.25,1.2)
def splash(t0,g):noise(t0,1.7,250,6500,g,lambda u:np.exp(-u*4)*np.minimum(1,u*30));kick(t0,.35)
noise(S(12)+.5,5.2,200,5000,.10,lambda u:np.sin(np.pi*u)**.6)
x=S(16)-.35;noise(x-1.2,4,40,260,.5,lambda u:np.sin(np.pi*u)**1.2);splash(x,.38);kick(x,.7);kick(x+.25,.4)
noise(S(18)+1.1,3,1500,8000,.05,lambda u:np.sin(np.pi*u))
for i in range(12):add(dry,S(18)+.5+i*.16,bell(74+[0,4,7,12,16,19][i%6]+(12 if i>5 else 0),1.6),.04,-.5+.09*i)
for i in range(7):add(dry,S(20)-.05+i*.13,bell(62+[0,4,7,9,12,16,19][i],.8),.09,-.5+.16*i)
kick(S(22)-.75,.6);noise(S(22)-.75,1.8,300,6000,.2,lambda u:np.exp(-u*5));noise(S(22)-2.2,1.45,300,5000,.1,lambda u:u**3)
for i,n in enumerate([81,86,88,93,90,98]):add(dry,S(24)+.1+i*.22,bell(n,3.5),.055,(-1)**i*.5)
for i in range(4):add(dry,S(25)-.2+i*.42,bell([74,78,81,71][i],1.5),.09,-.6+.4*i)
j=S(27)+.35;splash(j-.05,.3);splash(j+1.98,.36)
tt=np.arange(int(2.2*SR))/SR;f=190*(1+.7*np.sin(np.pi*tt/2.2));add(dry,j+.2,np.sin(2*np.pi*np.cumsum(f)/SR+.5*np.sin(2*np.pi*3*tt))*np.sin(np.pi*tt/2.2)**1.5,.07)
for i in range(22):kick(120.9+i*.17,.10+.06*(i%3==0))
noise(S(33)+.8,3.4,500,6000,.06,lambda u:np.sin(np.pi*u))
for i,n in enumerate([81,83,86,88,90,93]):add(dry,S(34)+.45+i*.07,bell(n,3),.08,-.3+.12*i)
for i,n in enumerate([86,90,93,98]):add(dry,S(40)+.2+i*.12,bell(n,4),.06,-.3+.2*i)
kick(S(40)+.1,.35)
def sea(d,lo,hi,rate):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n));t=np.arange(n)/SR;return x*(.45+.55*np.sin(2*np.pi*rate*t+rg.uniform(0,6))**2)*env(d,.8,.8)
def am(a,z,lo,hi,rt,g):
    for p in(-.8,.8):add(amb,a,sea(z-a,lo,hi,rt),g,p)
am(T['st'][1],LT-1,60,420,.09,.07);am(LT,73.7,200,2000,.12,.02);am(73.7,92.6,250,1300,.1,.014);am(92.6,103.5,200,900,.06,.009);am(103.5,107.8,60,330,.1,.08);am(107.8,114.7,200,2000,.12,.025);am(114.7,120.7,60,330,.1,.08);am(120.7,168,250,1300,.1,.014)
def chirp(f):
    d=rg.uniform(.07,.14);t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+rg.uniform(-2500,2500)*t*t))*np.sin(np.pi*t/d)**2
for lo,hi,cn in((S(20),85,10),(S(28),S(29),12),(S(35),S(41),36)):
    for _ in range(cn):
        t0=rg.uniform(lo,hi);f=rg.uniform(2600,4600);p=rg.uniform(-.9,.9)
        for z in range(rg.integers(2,5)):add(dry,t0+z*.15,chirp(f*rg.uniform(.92,1.08)),.015,p)
g=open('gen/music.py').read();i=g.index("ir=np.stack");end=END;exec(g[i:].replace("gen/","ep1/").replace("mus*.62","mus*.72"))
