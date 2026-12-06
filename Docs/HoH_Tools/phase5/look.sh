#!/bin/bash
# look.sh LABEL camX camY camZ tgtX tgtY tgtZ [FOV]
S=C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad
PY=$(python -c "import math,sys;a=[float(v) for v in sys.argv[1:]];dx,dy,dz=a[3]-a[0],a[4]-a[1],a[5]-a[2];print(round(math.degrees(math.atan2(dz,math.hypot(dx,dy))),1),round(math.degrees(math.atan2(dy,dx)),1))" $2 $3 $4 $5 $6 $7 | tr -d '\r')
set -- "$@"; P=${PY% *}; Y=${PY#* }
$S/shot.sh $1 $2 $3 $4 $P $Y ${8:-70}
