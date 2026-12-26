#!/bin/bash
# sheetq.sh OUT.jpg COLS WIDTH FILES...
O=$1; C=$2; W=$3; shift 3; n=$#; R=$(( (n+C-1)/C )); a=(); for f in "$@"; do a+=(-i "$f"); done; f=""; for ((i=0;i<n;i++)); do f+="[$i]scale=$W:-2[a$i];"; done; for ((i=0;i<n;i++)); do f+="[a$i]"; done; L=""; for ((i=0;i<n;i++)); do x=0; for ((k=0;k<i%C;k++)); do x="$x+w0"; done; y=0; for ((k=0;k<i/C;k++)); do y="$y+h0"; done; L+="${x}_$y|"; done
[ $n -eq 1 ] && ffmpeg -v error -y -i "$1" -vf scale=$W:-2 "$O" || ffmpeg -v error -y "${a[@]}" -filter_complex "${f}xstack=inputs=$n:layout=${L%|}:fill=black" -q:v 3 "$O"
