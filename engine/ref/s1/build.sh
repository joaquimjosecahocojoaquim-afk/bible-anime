cd /home/claude
head -129 ep1/page.html | sed 's/width=1920 height=1080/width=1080 height=1920/;s/const W=1920,H=1080/const W=1080,H=1920/' > s1/page.html; cat s1/scenes.js >> s1/page.html
