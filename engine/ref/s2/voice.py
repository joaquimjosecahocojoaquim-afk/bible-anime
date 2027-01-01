src=open('gen/voice.py').read()
L=[(0,"Who gave the animals their names?",.6),
(1,"Out of the ground, God formed every animal of the field,",.12),(1,"and every bird of the sky,",.35),
(2,"and brought them to the man,",.3),(2,"to see what he would call them.",.6),
(3,"Whatever the man called every living creature became its name.",.75),
(4,"The man gave names to all livestock,",.2),(4,"and to the birds of the sky,",.2),(4,"and to every animal of the field;",.75),
(5,"but for man, there was not found a helper comparable to him.",.9),
(6,"God caused the man to fall into a deep sleep.",.7),
(7,"And what came next?",.35),(7,"Genesis, chapter two.",2.1)]
a=src.index('L=[(');b=src.index('SR=48000')
src=src[:a]+src[b:]
src=src.replace('t=1.6;','t=.2;').replace('range(1,11)','range(1,8)').replace('gen/','s2/').replace('speed=.84','speed=.94')
exec(src)
