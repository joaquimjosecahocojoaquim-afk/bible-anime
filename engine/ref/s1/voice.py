src=open('gen/voice.py').read()
L=[(0,"These are the first words God speaks in the Bible.",.75),
(1,"The earth was formless and empty.",.45),(1,"Darkness was on the surface of the deep",.2),
(2,"and God's Spirit was hovering over the surface of the waters.",.75),
(3,"God said,",.4),(3,"Let there be light,",.75),
(4,"and there was light.",1.15),
(5,"God saw the light, and saw that it was good.",.6),
(6,"God divided the light from the darkness.",.6),
(7,"God called the light day, and the darkness he called night.",.65),
(8,"There was evening and there was morning, the first day.",.9),
(9,"And there was no sun yet.",.45),(9,"That comes on day four.",2.2)]
a=src.index('L=[(');b=src.index('SR=48000')
src=src[:a]+src[b:]
src=src.replace('t=1.6;','t=.25;').replace('range(1,11)','range(1,10)').replace('gen/','s1/')
L=[(a,b,c if c>2 else round(c*.72,2)) for a,b,c in L]
src=src.replace('speed=.84','speed=.94')
exec(src)
