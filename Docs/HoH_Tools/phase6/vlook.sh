#!/bin/bash
# vlook.sh LABEL camX camY camZ tgtX tgtY tgtZ [FOV]: moves the editor viewport camera there first (grass spawns around it), then captures
S=C:/Users/iaqda/AppData/Local/Temp/claude/s/644584468799/scratchpad
PY=$(python -c "import math,sys;a=[float(v) for v in sys.argv[1:]];dx,dy,dz=a[3]-a[0],a[4]-a[1],a[5]-a[2];print(round(math.degrees(math.atan2(dz,math.hypot(dx,dy))),1),round(math.degrees(math.atan2(dy,dx)),1))" $2 $3 $4 $5 $6 $7 | tr -d '\r')
P=${PY% *}; Y=${PY#* }
printf 'unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).set_level_viewport_camera_info(unreal.Vector(%s*100,%s*100,%s*100), unreal.Rotator(roll=0,pitch=%s,yaw=%s))\n' $2 $3 $4 $P $Y | $S/job.sh vc_$1 30 >/dev/null
sleep ${VWAIT:-6}
$S/shot.sh $1 $2 $3 $4 $P $Y ${8:-70}
