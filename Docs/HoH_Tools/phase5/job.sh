#!/bin/sh
D=C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad/bridge; N=$1; T=${2:-300}
rm -f "$D/$N.out" "$D/$N.done"; cat > "$D/$N.tmp" && mv "$D/$N.tmp" "$D/$N.py"
i=0; while [ ! -f "$D/$N.out" ]; do i=$((i+1)); [ $i -gt $((T*2)) ] && { echo TIMEOUT; exit 1; }; sleep 0.5; done; cat "$D/$N.out"
