cd /home/claude; bash ep2/build.sh 2>/dev/null; rm -f ep2/s??.jpg; python3 ep2/render.py still "$@"; ffmpeg -y -loglevel error -i ep2/s%02d.jpg -vf "scale=640:-1,tile=3x5" ep2/sheet%d.jpg
