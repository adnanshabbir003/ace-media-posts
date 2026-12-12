# assemble.sh main.mp4 end.v.mp4 audio.wav out.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); E=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $2)
T=$(python3 -c "print($D+$E)")
ffmpeg -y -loglevel error -i $1 -i $2 -i $3 -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0[v];[2:a]atrim=0:$T,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print($T-0.8)"):d=0.8,loudnorm=I=-14:TP=-1[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $4
ffprobe -v error -show_entries format=duration -of csv=p=0 $4
