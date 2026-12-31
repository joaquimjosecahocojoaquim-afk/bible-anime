cd /home/claude
n=$(grep -n "new shots" ep1/page.html | cut -d: -f1)
head -$((n-1)) ep1/page.html > ep2/page.html; cat ep2/scenes.js >> ep2/page.html
sed 's#ep1/#ep2/#g' ep1/render.py > ep2/render.py; cp -n ep1/an.json ep2/
