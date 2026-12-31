#!/bin/sh
# Tiles frames of a GIF into one PNG so motion can be reviewed as a still.
# Usage: tools/contact-sheet.sh in.gif out.png START_FRAME STEP COLSxROWS
ffmpeg -y -v error -i "$1" -vf "select='gte(n,$3)*not(mod(n-$3,$4))',scale=700:-1,tile=$5:padding=8" -frames:v 1 "$2"
