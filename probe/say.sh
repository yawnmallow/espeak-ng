#!/bin/sh
# usage: probe/say.sh <out dir>
mkdir -p "$1"; n=0
while IFS= read -r w; do
  n=$((n+1)); build/src/espeak-ng -v de -s 130 -w "$1/$(printf %02d $n).wav" "$w"
done < probe/say.txt
