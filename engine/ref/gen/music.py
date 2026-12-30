import numpy as np, soundfile as sf, json
from scipy.signal import lfilter, fftconvolve, butter, sosfilt
T=json.load(open('gen/t.json'));L=T['lines'];st=T['st']+[T['dur']];SR=48000;N=T['frames']*1600
v,_=sf.read('gen/voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];rg=np.random.default_rng(2)
S=lambda i:L[i]['s'];hz=lambda n:440*2**((n-69)/12)
dry=np.zeros((2,N));amb=np.zeros((2,N))
def add(b,t,x,g,p=0):
    a=int(t*SR)
    if a<0:x=x[-a:];a=0
    if a>=N:return
    x=x[:N-a];b[0,a:a+len(x)]+=g*x*(1-p)**.5;b[1,a:a+len(x)]+=g*x*(1+p)**.5
def env(d,a,r):
    n=int(d*SR);t=np.arange(n)/SR;return np.minimum(1,np.minimum(t/a,(d-t)/r)).clip(0)**1.5
def pad(n,d,br=1.):
    t=np.arange(int(d*SR))/SR;x=0
    for det in(-.06,.05,0):
        f=hz(n+det);ph=2*np.pi*f*t+.25*np.sin(2*np.pi*4.6*t+det*40)*min(1,f/300)
        for h in range(1,8):
            if f*h<6000:x=x+np.sin(h*ph+rg.uniform(0,6))/h**(2.1-.45*br)
    return x/3
def bell(n,d=3.5):
    t=np.arange(int(d*SR))/SR;f=hz(n);return(np.sin(2*np.pi*f*t)*np.exp(-t*1.4)+.4*np.sin(2*np.pi*2*f*t)*np.exp(-t*2.6)+.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*5))*np.minimum(1,t*250)
def ch(t,d,notes,g,br=1):
    for i,n in enumerate(notes):add(dry,t-.9,pad(n,d+2.2,br)*env(d+2.2,1.4,1.6),g*(1.3 if i==0 else .8),(-.5+i/len(notes)))
Dm=[38,50,57,62,65];Bb=[34,46,58,62,65];D=[38,50,57,62,66,69];G=[43,50,59,62,67];A=[45,52,57,61,64];Bm=[47,54,59,62,66];Em=[40,52,59,64,67];Fs=[42,54,57,61,66]
ch(0,st[1],[38,50,57],.05,.4)
a=st[1];b=S(8)-.2;m=(a+b)/2;ch(a,m-a,Dm[:4],.055,.4);ch(m,b-m,Bb,.055,.5)
# progression after light until end
seq=[D,G,Bm,A,D,G,Em,A];t=b;k=0;end=T['dur']
gain=lambda t:.062 if t<st[5] else .05 if t<st[6] else .058 if t<st[8] else .066 if t<st[10] else .05
while t<end-5:
    d=6.4;ch(t,d,seq[k%8],gain(t)*(1.35 if k==0 else 1),1.0 if k==0 else .75)
    c=[n+12 for n in seq[k%8][2:]]
    for j in range(8):
        if t>st[3]-1:add(dry,t+j*.8,bell(c[[0,1,2,1,2,0,1,2][j]%len(c)]+(12 if j in(4,) else 0),2.6),.035,-.4+.1*j)
    t+=d;k+=1
ch(t,end-t+1,D,.055,.6)
# riser + light
n=int(3*SR);x=rg.normal(0,1,n);x=sosfilt(butter(2,[300,3500],'band',fs=SR,output='sos'),x)*np.linspace(0,1,n)**3;add(dry,b-3,x,.10)
tt=np.arange(int(4*SR))/SR;add(dry,b,np.sin(2*np.pi*(38*tt+14*(1-np.exp(-tt*6))/6*6))*np.exp(-tt*1.5),.35)
for i,q in enumerate([74,78,81,86,90]):add(dry,b+.1+i*.09,bell(q,4),.07,.3*(-1)**i)
for i in(24,40):
    for j,q in enumerate([86,90,93]):add(dry,S(i)+.2+j*.14,bell(q,4),.045,-.3+.3*j)
# ambience
def sea(d,lo,hi,rate):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n));t=np.arange(n)/SR;return x*(.45+.55*np.sin(2*np.pi*rate*t+rg.uniform(0,6))**2)*env(d,1.2,1.2)
def am(i,j,lo,hi,r,g):
    for p in(-.8,.8):add(amb,st[i]-.6,sea(st[j]-st[i]+1.2,lo,hi,r),g,p)
am(1,2,60,420,.07,.05);am(2,5,150,1500,.09,.022);am(5,6,200,900,.05,.010);am(7,10,200,1100,.06,.012);am(6,7,60,330,.1,.07)
def chirp(f):
    d=rg.uniform(.07,.14);t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+rg.uniform(-2500,2500)*t*t))*np.sin(np.pi*t/d)**2
for lo,hi,c in((S(20),st[5],14),(S(28),S(29)+2,14),(st[8]+1,st[10]-1,46)):
    for _ in range(c):
        t0=rg.uniform(lo,hi);f=rg.uniform(2600,4600);p=rg.uniform(-.9,.9)
        for z in range(rg.integers(2,5)):add(dry,t0+z*.15,chirp(f*rg.uniform(.92,1.08)),.016,p)
for _ in range(26):
    t0=rg.uniform(S(23)+1,st[6]-.5);p=rg.uniform(-.9,.9)
    x=np.concatenate([np.sin(2*np.pi*4300*np.arange(900)/SR)*np.hanning(900)if q%2==0 else np.zeros(900)for q in range(8)]);add(amb,t0,x,.012,p)
def wh(t0,f0,f1,d):
    t=np.arange(int(d*SR))/SR;f=f0*(f1/f0)**(t/d);x=np.sin(2*np.pi*np.cumsum(f)/SR+.6*np.sin(2*np.pi*3*t));add(dry,t0,x*np.sin(np.pi*t/d)**1.5,.06)
wh(S(27)-.6,140,230,2.4);wh(S(27)+2.2,250,150,1.8)
ir=np.stack([rg.normal(0,1,int(3.2*SR))*np.exp(-np.arange(int(3.2*SR))/SR*2.1) for _ in(0,1)]);ir=sosfilt(butter(2,[180,5200],'band',fs=SR,output='sos'),ir,axis=1);ir/=np.sqrt((ir**2).sum(1,keepdims=True))
wet=np.stack([fftconvolve(dry[i],ir[i])[:N] for i in(0,1)])
e=np.abs(v);k=np.exp(-1/(.25*SR));e=lfilter([1-k],[1,-k],e);duck=1/(1+e*9)
vr=fftconvolve(v,ir[0])[:N]
mus=(dry*.75+wet*.55)*duck+amb*.9;f=np.minimum(1,(end-np.arange(N)/SR)/2.5).clip(0)
out=(mus*.62+v+.05*vr)*f;print('voice',np.sqrt((v[np.abs(v)>.02]**2).mean()),'mus',np.sqrt((mus**2).mean()*.38),'pk',np.abs(out).max())
sf.write('gen/mix.wav',(out/max(1,np.abs(out).max()/.95)).T,SR)
