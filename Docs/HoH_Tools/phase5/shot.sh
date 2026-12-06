#!/bin/bash
# shot.sh LABEL X Y Z PITCH YAW [FOV] -> shots/LABEL.png (960x540)
S=C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad
L=$1; FOV=${7:-80}
printf 'LABEL="%s"; X=%s; Y=%s; Z=%s; PITCH=%s; YAW=%s; FOV=%s; W=960; H=540; FRAMES=120\nexec(open(r"%s/p4/hshot_lib.py", encoding="utf-8").read())\n' "$L" "$2" "$3" "$4" "$5" "$6" "$FOV" "$S" | $S/job.sh hs_$L 60 > /dev/null || exit 1
for i in $(seq 1 240); do [ -f "$S/shots/$L.png" ] && { sleep 0.5; echo "$S/shots/$L.png"; exit 0; }; sleep 0.5; done; echo "no shot"; exit 1
