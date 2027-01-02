cd /home/claude; python3 ep3/build.py && rm -f ep3/s??.jpg ep3/sheet*.jpg; python3 ep3/render.py still "$@"; ffmpeg -y -loglevel error -i ep3/s%02d.jpg -vf "scale=640:-1,tile=3x4" ep3/sheet%d.jpg
