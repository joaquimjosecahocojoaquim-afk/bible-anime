# Genesis 2: original score. Pastoral 3/4 feel in F, wooden flute + harp + strings.
src=open('gen/music.py').read();head=src[:src.index("ch(0,st[1]")].replace("gen/","ep2/");exec(head)
rg=np.random.default_rng(22);E=lambda i:L[i]['e'];END=T['dur']
def kick(t0,g):
    t=np.arange(int(1.6*SR))/SR;add(dry,t0,np.sin(2*np.pi*(44*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*3.2),g)
def noise(t0,d,lo,hi,g,shape,p=0):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n))*shape(np.linspace(0,1,n));add(dry,t0,x,g,p)
def harp(n,d=2.2):
    t=np.arange(int(d*SR))/SR;f=hz(n);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(1.6+h*1.1))/h**1.3 for h in range(1,7) if f*h<9000)*np.minimum(1,t*400)*.6
def flute(n,d):
    t=np.arange(int(d*SR))/SR;f=hz(n);v=1+.006*np.sin(2*np.pi*5.1*t)*np.minimum(1,t/.5);ph=2*np.pi*np.cumsum(f*v)/SR
    x=np.sin(ph)+.28*np.sin(2*ph)+.09*np.sin(3*ph)+.05*sosfilt(butter(2,[f*.9,min(f*2.2,9000)],'band',fs=SR,output='sos'),rg.normal(0,1,len(t)));return x*np.minimum(1,t/.09)*np.minimum(1,(d-t)/.18).clip(0)
F=[41,53,57,60,65];C=[36,52,55,60,64];Dm=[38,53,57,62,65];Bb=[34,53,58,62,65];Gm=[43,50,58,62,67];Am=[45,52,57,60,64];Fm=[41,53,56,60,65];Db=[37,53,56,61,65];CS=[36,53,55,60,65]
def sect(a,b,sq,g=.06,br=.9,hp=.07,pat=(0,2,3,4,3,2),mel=None,d=4.8,beat=0):
    n=max(1,round((b-a)/d));d=(b-a)/n
    for k in range(n):
        t=a+k*d;c=sq[k%len(sq)];ch(t,d,c,g,br);s=d/len(pat)
        if hp:
            for j,q in enumerate(pat):add(dry,t+j*s+rg.uniform(0,.012),harp(c[q%len(c)]+12),hp*(1.2 if j==0 else .85),-.45+.15*(j%6))
        if beat:kick(t,beat);kick(t+d/2,beat*.55)
        if mel:
            u=t
            for(n0,l) in mel[k%len(mel)]:
                if n0:add(dry,u,flute(n0,l*d*.97),.036,.2)
                u+=l*d
m1=[[(72,.5),(74,.17),(77,.33)],[(76,.5),(72,.5)],[(74,.33),(72,.17),(69,.5)],[(70,.33),(72,.33),(74,.34)]]
m2=[[(77,.33),(79,.17),(81,.5)],[(79,.5),(76,.5)],[(77,.33),(74,.67)],[(74,.25),(76,.25),(77,.5)]]
P=[F,C,Dm,Bb]
sect(0,st[1],[F,Bb,CS],.055,.7,.06,mel=[[(72,.5),(77,.5)],[(74,.6),(0,.4)],[(72,1)]],d=3.5)
sect(st[1],st[2],P,.055,.7,.07,mel=m1)
sect(st[2],S(9)-.4,[Dm,Gm],.05,.5,.03,pat=(0,3),d=5)
sect(S(9)-.4,st[3],[Bb,C],.055,.7,.05)
sect(st[3],S(12)-.15,[Dm,Bb,Gm,C],.06,.9,.04,pat=(0,2,4),d=2.45)
sect(S(12)-.15,st[4],[F],.095,1.1,.09,mel=[[(77,.4),(81,.6)]])
sect(st[4],S(17)-.4,[F,Bb,C,F,Dm,Bb],.066,1,.085,mel=m2,d=4.0,beat=.12)
sect(S(17)-.4,st[5],[Dm,Db],.06,.6,.035,pat=(0,3,4),d=3)
sect(st[5],st[6],[Bb,F,C,Dm,Gm],.062,.95,.085,pat=(0,2,3,4,2,3,4,3),mel=m1,d=4.4,beat=.12)
sect(st[6],S(25)-.3,[F,Bb],.06,.9,.08,mel=m1,d=3.1)
sect(S(25)-.3,S(27)-.3,[C,F],.07,1.05,.07,d=3.7)
sect(S(27)-.3,S(28)-.25,[Fm,Db],.065,.7,.03,pat=(0,3,4),d=2.9)
sect(S(28)-.25,st[7]-.4,[Dm],.06,.4,0)
sect(st[7],st[8],[Dm,Bb,Gm],.055,.6,.045,pat=(0,3,4,2),mel=[[(69,.6),(74,.4)],[(72,.4),(70,.6)],[(67,.5),(70,.5)]],d=3.4)
sect(st[8],S(36)-.4,[F,C,Bb,F,Dm,C],.066,1.05,.09,pat=(0,2,4,2,3,4,2,4),mel=m2,d=4.1,beat=.16)
sect(S(36)-.4,st[9],[Gm,Dm],.05,.5,.04,pat=(0,3,4),mel=[[(70,1)],[(69,1)]],d=2.6)
sect(st[9],S(39)-.4,[Bb,F],.05,.45,.05,pat=(0,4,3),mel=[[(77,.5),(74,.5)],[(72,1)]],d=5.6)
sect(S(39)-.4,st[10],[Dm,C],.068,1,.08,d=3.3)
sect(st[10],st[12],[F,C,Dm,Bb,F,Bb],.072,1.1,.09,mel=m2,d=4.55,beat=.13)
sect(st[12],END-3.4,[Dm,Db],.06,.5,.03,pat=(0,3,4),d=4)
ch(END-3.4,4.5,Dm,.055,.5)
# accents
sw=lambda u:np.sin(np.pi*u)**2
def gl(t0,ns,g=.06,s=.08):
    for i,n in enumerate(ns):add(dry,t0+i*s,bell(n,2.8),g,-.5+i/len(ns))
for x in(S(4)-.4,S(14)-.1,S(15)-.3,S(15)+3.3,S(16)-.4,S(19)-.15,S(20)+2.9,S(21)-.25,S(23)+1.5,S(25)-.3,S(26)-.2,S(27)-.3,S(33)-.2,S(35)-.3,S(40)-.35,S(43)-.3,S(46)-.4):noise(x-.24,.6,400,7000,.09,sw)
for i in range(6):add(dry,S(2)+.05+i*.5,bell(77+[0,2,4,7,9,12][i],2),.05,-.6+.2*i)
gl(S(3)-.15,[77,81,84,89,93],.075);kick(S(3)-.1,.3)
noise(S(7)-.3,S(9)-S(7),250,1200,.035,lambda u:np.sin(np.pi*u)*(.6+.4*np.sin(u*30)))          # dry wind
noise(S(10)+.2,4,600,3500,.05,sw);noise(S(11)+.1,3.4,500,2600,.10,lambda u:np.sin(np.pi*u)**1.5) # dust, breath
for i in range(5):kick(S(11)+2.2+i*.72,.16+.03*i);kick(S(11)+2.4+i*.72,.1+.02*i)                # heartbeat
gl(S(12)+.2,[77,81,84,88,93],.08);kick(S(12)+.2,.45)
for i in range(3):gl(S(15)+3.3+i*.35,[81+i*3],.09)
gl(S(16)-.1,[84,88,89,93,96,101],.05,.13);gl(S(20)+3,[93,96,100,105,100],.045,.11)
kick(S(27)+2.2,.5);noise(S(27)+2.1,.7,300,5000,.12,lambda u:np.exp(-u*5))
add(dry,S(28)+2.8,bell(62,5),.12);add(dry,S(28)+2.8,bell(50,5),.12)
gl(S(31),[77,82,86,89],.05,.16)
for d in(.1,.5,.9,1.3,1.8,2.1):kick(S(32)-.25+d,.4);noise(S(32)-.25+d,.9,90,900,.14,lambda u:np.exp(-u*5))
for i in range(4):kick(S(34)-.25+i*.95,.3);noise(S(34)-.3+i*.95,.5,500,6000,.10,sw,-.5+.33*i);add(dry,S(34)-.2+i*.95,harp([65,69,72,77][i]),.13)
gl(S(38)+1.1,[72,77,81,84,89,93],.05,.3)
gl(S(39)+1.3,[77,81,84,89,93,96],.07,.09);kick(S(39)+1.3,.35)
gl(S(42)-.3,[77,81,84,89],.06);gl(S(45)-.3,[77,81,84,88,89,93],.07);kick(S(45)-.2,.35)
noise(S(47)+2.2,1.3,3500,9000,.045,lambda u:np.sin(np.pi*u)**.7)
# ambience
def sea(d,lo,hi,rate):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n));t=np.arange(n)/SR;return x*(.5+.5*np.sin(2*np.pi*rate*t+rg.uniform(0,6))**2)*env(d,.8,.8)
def am(a,z,lo,hi,rt,g):
    for p in(-.8,.8):add(amb,a,sea(z-a,lo,hi,rt),g,p)
am(st[1],S(4),200,1100,.1,.018);am(S(9)-.4,st[3],1500,6000,.2,.008);am(st[4],st[5],250,1300,.1,.012);am(st[5],S(19),300,4500,.4,.035);am(S(19),st[6],300,2000,.2,.014);am(st[6],S(27)-.3,250,1300,.1,.012);am(st[8],S(36),250,1300,.1,.012);am(S(40),st[12],250,1300,.1,.012);am(st[12],END,100,600,.08,.02)
def chirp(f):
    d=rg.uniform(.07,.14);t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+rg.uniform(-2500,2500)*t*t))*np.sin(np.pi*t/d)**2
for lo,hi,cn in((st[4],S(17)-1,24),(st[6],S(27)-1,16),(S(32)+3,S(36)-1,30),(S(40),st[12]-1,34)):
    for _ in range(cn):
        t0=rg.uniform(lo,hi);f=rg.uniform(2600,4600);p=rg.uniform(-.9,.9)
        for z in range(rg.integers(2,5)):add(dry,t0+z*.15,chirp(f*rg.uniform(.92,1.08)),.013,p)
for lo,hi in((S(30),st[8]-.5),(S(36),S(39)-.6)):
    for _ in range(int((hi-lo)*1.6)):
        t0=rg.uniform(lo,hi);p=rg.uniform(-.9,.9);x=np.concatenate([np.sin(2*np.pi*4300*np.arange(900)/SR)*np.hanning(900)if q%2==0 else np.zeros(900)for q in range(8)]);add(amb,t0,x,.010,p)
g=open('gen/music.py').read();i=g.index("ir=np.stack");end=END;exec(g[i:].replace("gen/","ep2/").replace("mus*.62","mus*.72"))
