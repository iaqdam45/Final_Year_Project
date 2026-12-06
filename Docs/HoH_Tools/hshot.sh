#!/bin/bash
# usage: hshot.sh LABEL X Y Z PITCH YAW [FOV] [FRAMES]  (metres, degrees) -> shots/LABEL.png
H=/c/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh
J=/c/Users/iaqda/AppData/Local/Temp/claude/s/200051826410/scratchpad/job.sh
L=$1; FOV=${7:-80}; F=${8:-60}
printf 'LABEL="%s"; X=%s; Y=%s; Z=%s; PITCH=%s; YAW=%s; FOV=%s; W=1600; H=900; FRAMES=%s\nexec(open(r"C:/Users/iaqda/AppData/Local/Temp/claude/s/174061791895/scratchpad/hoh/hshot_lib.py", encoding="utf-8").read())\n' "$L" "$2" "$3" "$4" "$5" "$6" "$FOV" "$F" | bash $J hs_$L 60 > /dev/null || exit 1
for i in $(seq 1 240); do
  if [ -f "$H/shots/$L.png" ]; then sleep 0.5; echo "$H/shots/$L.png"; exit 0; fi
  sleep 0.5
done
echo "no shot file"; exit 1
