#!/bin/bash
# Makes one overview of several finished pairs. Usage: tools/view.sh out.png columns width file...
o=$1; c=$2; w=$3; shift 3; a=(); for f in "$@"; do a+=("$f[0]"); done
montage "${a[@]}" -tile "${c}x" -geometry "${w}x+4+4" "PNG24:$o"
