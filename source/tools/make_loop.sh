#!/usr/bin/env bash
# Cut the headlight glare off the start of a Flow clip and build a seamless loop:
# the clip's first second after the cut (HEAD) dissolves over the last second (TAIL), so the end lands
# exactly where the loop restarts.  usage: make_loop.sh in.mp4 out-base start_seconds
set -e
in="$1"; out="$2"; s="$3"; x=1.0
m=$(python -c "print($s+$x)")
end=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
len=$(python -c "print(round($end-$m-0.05,3))"); off=$(python -c "print(round($len-$x,3))")
ffmpeg -v error -y -i "$in" -filter_complex \
 "[0:v]trim=start=$m:end=$(python -c "print($m+$len)"),setpts=PTS-STARTPTS[main]; \
  [0:v]trim=start=$s:end=$m,setpts=PTS-STARTPTS[head]; \
  [main][head]xfade=transition=fade:duration=$x:offset=$off,format=yuv420p[v]" \
 -map "[v]" -an -c:v libx264 -crf 21 -preset slow -movflags +faststart "$out-loop.mp4"
ffmpeg -v error -y -ss "$m" -i "$in" -frames:v 1 -c:v libwebp -quality 82 "$out.webp"
echo "$out-loop.mp4 $(du -k "$out-loop.mp4" | cut -f1) KB, $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out-loop.mp4") s"
