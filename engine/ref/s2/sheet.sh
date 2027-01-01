cd /home/claude; bash s2/build.sh; rm -f s2/s??.jpg; python3 s2/render.py still $@; ffmpeg -y -loglevel error -i s2/s%02d.jpg -vf "scale=360:-1,tile=6x2" -frames:v 1 s2/sheet.jpg
