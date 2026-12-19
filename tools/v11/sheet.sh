# sheet.sh video.mp4 out.jpg : 12 frames contact sheet
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1)
ffmpeg -y -loglevel error -i $1 -vf "fps=12/$d,scale=270:480,tile=6x2" -frames:v 1 $2
