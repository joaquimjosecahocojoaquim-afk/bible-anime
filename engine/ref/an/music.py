src=open('gen/music.py').read();head=src[:src.index("ch(0,st[1]")].replace("gen/","an/")
exec(head)
def kick(t0,g):
    t=np.arange(int(1.6*SR))/SR;add(dry,t0,np.sin(2*np.pi*(44*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*3.2)+rg.normal(0,1,len(t))*np.exp(-t*30)*.15,g)
def noise(t0,d,lo,hi,g,shape):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n))*shape(np.linspace(0,1,n));add(dry,t0,x,g)
end=T['dur'];b=S(1)
b=L[1]['e']+.75
ch(0,b,[38,50,57,64],.05,.5)
noise(b-1.8,1.8,300,6000,.16,lambda u:u**4);kick(b,.6);noise(b,2.2,200,5000,.2,lambda u:np.exp(-u*6))
seq=[D,A,Bm,G,D,A,G,D];t=b+.05;k=0
while t<end-2:
    d=(end-b)/8*1.0;ch(t,d,seq[k%8],.075,1.05)
    c=[n+12 for n in seq[k%8][1:]];st8=d/12
    for j in range(12):add(dry,t+j*st8,bell(c[[0,2,3,1,2,3,0,2,3,1,3,2][j]%len(c)]+(12 if j in(2,5,8,10) else 0),1.8),.06 if j%3 else .085,-.5+.09*j)
    if k>0:kick(t,.22)
    t+=d;k+=1
for i,n in enumerate([81,83,86,88,90]):add(dry,S(5)+.45+i*.07,bell(n,3),.08,-.3+.15*i)
j=S(3)+.35
noise(j-.1,1.5,250,6500,.30,lambda u:np.exp(-u*4)*np.minimum(1,u*30));noise(j+1.98,1.8,150,6000,.38,lambda u:np.exp(-u*4)*np.minimum(1,u*30));kick(j+2.02,.45)
t=np.arange(int(2.2*SR))/SR;f=190*(1+.7*np.sin(np.pi*t/2.2));add(dry,j+.2,np.sin(2*np.pi*np.cumsum(f)/SR+.5*np.sin(2*np.pi*3*t))*np.sin(np.pi*t/2.2)**1.5,.07)
def sea(d,lo,hi,rate):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n));t=np.arange(n)/SR;return x*(.45+.55*np.sin(2*np.pi*rate*t+rg.uniform(0,6))**2)*env(d,.8,.8)
for p in(-.8,.8):add(amb,b,sea(st[2]-b,200,2000,.12),.03,p);add(amb,st[2],sea(end-st[2],250,1300,.1),.02,p)
i=src.index("ir=np.stack");exec(src[i:].replace("gen/","an/").replace("mus*.62","mus*.75"))
