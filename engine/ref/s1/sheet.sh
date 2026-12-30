cd /home/claude; bash s1/build.sh; rm -f s1/s??.jpg; python3 s1/render.py still $@; ffmpeg -y -loglevel error -i s1/s%02d.jpg -vf "scale=360:-1,tile=6x2" -frames:v 1 s1/sheet.jpg
