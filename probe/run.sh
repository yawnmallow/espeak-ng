#!/bin/sh
# usage: probe/run.sh <outfile>
export ESPEAK_DATA_PATH="$PWD/build"
while IFS= read -r w; do
  x=$(build/src/espeak-ng -v de -q -x "$w" 2>&1 | tr -d '\n')
  i=$(build/src/espeak-ng -v de -q --ipa "$w" 2>&1 | tr -d '\n')
  printf '%s\t%s\t%s\n' "$w" "$x" "$i"
done < probe/words.txt > "$1"
