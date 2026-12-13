set -e
cd /tmp/on
ffmpeg -v error -y -framerate 30 -start_number 1 -i comp/c%04d.png -i mix.wav \
 -filter_complex "[0]setsar=1,format=yuv420p,ass=subs.ass[v]" \
 -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 22 -r 30 -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart hiroo-onoda.mp4
ffprobe -v error -show_entries format=duration:format=size -of csv=p=0 hiroo-onoda.mp4
