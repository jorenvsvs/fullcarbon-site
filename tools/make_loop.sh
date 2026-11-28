#!/bin/bash
# Usage: [SPEED=2] make_loop.sh "source.mp4" output.mp4 "start:dur start:dur ..."   (0.3 s crossfades, 960x540, muted)
# dur is source seconds; SPEED>1 plays the snippets faster.
F="$1"; O="$2"; SEGS="$3"; X=0.3; SPEED=${SPEED:-1}
args=(); fc=""; i=0; lens=()
for s in $SEGS; do st=${s%:*}; du=${s#*:}; args+=(-ss "$st" -t "$du" -i "$F"); fc+="[$i:v]scale=960:540,setpts=(PTS-STARTPTS)/$SPEED,fps=25[v$i];"; lens+=("$(python3 -c "print($du/$SPEED)")"); i=$((i+1)); done
prev=v0; off=0
for ((j=1;j<i;j++)); do off=$(python3 -c "print(round($off+${lens[$((j-1))]}-$X,3))"); fc+="[$prev][v$j]xfade=transition=fade:duration=$X:offset=$off[x$j];"; prev=x$j; done
ffmpeg -loglevel error -y "${args[@]}" -filter_complex "${fc%;}" -map "[$prev]" -an -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -movflags +faststart "$O"
