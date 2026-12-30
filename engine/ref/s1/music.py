# original score for the short: low pulse + choir pad, silence before "Let there be light", bright release
src=open('an/music.py').read();i=src.index("ch(0,b,[38,50,57,64]")
exec(src[:i].replace("an/","s1/"))
END=T['dur'];LT=S(6)-.12;stt=T['st']
Em9=[40,52,59,62,66];C=[36,48,55,64,67];Am=[45,52,57,60,64];Bs=[47,52,54,59,64]
E_=[40,52,56,59,64,68];B_=[47,54,59,63,66];Cs=[49,52,56,61,64];A_=[45,52,57,61,64]
ch(0,stt[1],Em9,.07,.8);ch(stt[1],stt[2]-stt[1],C,.07,.6);ch(stt[2],stt[4]-stt[2],Am,.07,.75);ch(stt[4],1.6,Bs,.055,.6)
t=0
while t<stt[4]-.2:                      # heartbeat pulse
    kick(t,.36);kick(t+.33,.2);t+=1.2
for j,q in enumerate([76,83,88]):add(dry,.05+j*.16,bell(q,4),.09,-.3+.3*j)
for x in(stt[1],stt[3]):noise(x-.35,.7,300,5000,.12,lambda u:np.sin(np.pi*u)**2)
for a0 in np.arange(stt[3],stt[4]-1,1.05):noise(a0,2.2,500,3500,.075,lambda u:np.sin(np.pi*u)**2)   # wind
n=rg
for q,x in enumerate([S(4),S(5),S(5)+.62]):add(dry,x,bell(64+[0,7,12][q],4),.07,0)
noise(LT-1.5,1.5,300,7000,.22,lambda u:u**4);kick(LT,.8);noise(LT,2.6,200,6000,.26,lambda u:np.exp(-u*5));kick(LT+.4,.3)
for i,q in enumerate([76,80,83,88,92,95]):add(dry,LT+.05+i*.08,bell(q,4),.085,-.6+.24*i)
seq=[E_,B_,Cs,A_,E_,B_,A_,E_];t=LT;k=0;d=(END-LT-2.6)/7
while k<8:
    ln=d if k<7 else END-t+1
    ch(t,ln,seq[k],.082,1.05);cc=[q+12 for q in seq[k][1:]];h=d/8
    if k<7:
        for j in range(8):add(dry,t+j*h,bell(cc[[0,2,1,3,2,3,1,2][j]%len(cc)]+(12 if j in(3,7)else 0),1.9),.07 if j%2==0 else .05,-.5+.14*j)
        kick(t,.26);kick(t+d/2,.17);noise(t+d/2,.35,2500,9000,.035,lambda u:np.exp(-u*7))
    t+=d;k+=1
for x in(stt[5],stt[6],stt[7],stt[8],stt[9]):noise(x-.3,.65,400,7000,.15,lambda u:np.sin(np.pi*u)**2)
kick(S(9)+1.62,.45);kick(E(10)-.9 if False else L[10]['e']-.92,.5)
for i,q in enumerate([80,83,88]):add(dry,S(12)+.05+i*.1,bell(q,3),.07,-.3+.3*i)
def sea(d,lo,hi,rate):
    m=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,m));u=np.arange(m)/SR;return x*(.45+.55*np.sin(2*np.pi*rate*u+rg.uniform(0,6))**2)*env(d,.6,.6)
for p in(-.8,.8):add(amb,stt[1],sea(stt[4]-stt[1],50,450,.14),.11,p);add(amb,LT,sea(END-LT,250,2200,.13),.022,p)
g=open('gen/music.py').read();i=g.index("ir=np.stack");end=END;exec(g[i:].replace("gen/","s1/").replace("mus*.62","mus*.74").replace("/2.5).clip","/.9).clip"))
