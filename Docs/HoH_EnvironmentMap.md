# HoH Environment Map: L_HunzaValley (story-step handoff, 2026-12-07)

Level: **/Game/Maps/L_HunzaValley** (main menu Play opens it). Coordinates are in metres (Unreal cm / 100), +X east, +Y south, Z is world height.
All markers are empty TargetPoints in the Outliner folder **Locations**. Pick by label.

## Markers (42)
| Marker | X, Y, Z (m) | Purpose |
|---|---|---|
| LOC_AmbushClearing | 672, -275, 96 | Ambush clearing centre |
| LOC_AmbushEntry | 666, -261, 99 | Ambush clearing entry |
| LOC_AmbushExit | 679, -288, 97 | Ambush clearing exit |
| LOC_BabaHut | -378, -119, 199 | Baba Roshan's hut door |
| LOC_BossArena | 782, -523, 100 | Boss arena centre |
| LOC_CliffPathStart | 140, 122, 64 | Cliff ledge path start |
| LOC_CrumblingSection | 397, 119, 91 | Crumbling ledge (CrumblingLedge_Piece_1-4) |
| LOC_FirstApple | 172, 522, 22 | First apple pickup, near the footbridge |
| LOC_ForestEdge | -20, -150, 108 | Forest entry |
| LOC_ForestLog_1 | 22, -219, 115 | Crawl-under log choke point 1 |
| LOC_ForestLog_2 | 4, -409, 136 | Crawl-under log choke point 2 |
| LOC_ForestLog_3 | -62, -264, 121 | Crawl-under log choke point 3 |
| LOC_ForestScare | 94, -371, 131 | Scare clearing |
| LOC_ForestStash | -130, -420, 140 | Hidden stash at end of side path |
| LOC_GorgeEntrance | 592, -58, 116 | Gorge into the dark valley |
| LOC_HutCarvingWall | -387, -126, 200 | Blank back wall for the carving |
| LOC_HutDescent | -330, -80, 178 | Start of descent back to village |
| LOC_HutInterior | -383, -122, 200 | Inside the hut |
| LOC_KarimHouse | -120, 111, 69 | Karim's front door |
| LOC_Nightfall | -566, -51, 171 | Where night falls on the trail |
| LOC_Rockfall | 273, 141, 74 | Rockfall event spot |
| LOC_Rune_Crouch | 803, -438, 104 | Rune disc: crouch (behind overhang) |
| LOC_Rune_Fight | 700, -440, 104 | Rune disc: fight |
| LOC_Rune_Ledge | 722, -447, 110 | Rune disc: ledge (top of jump steps) |
| LOC_Rune_Open | 790, -415, 104 | Rune disc: open |
| LOC_Shelter_1 | -474, 191, 74 | Rock shelter 1 (fire pit) |
| LOC_Shelter_2 | -516, 104, 114 | Rock shelter 2 |
| LOC_Shelter_3 | -546, -13, 157 | Rock shelter 3 |
| LOC_SideStreetHouse | -160, 222, 62 | Side-street house (later collapse) |
| LOC_StaffAltar | 562, 53, 112 | Shrine altar (staff) |
| LOC_StartCube | 250, 600, 39 | Player spawn / awakening, snowy south bank |
| LOC_TrailStart | -200, 190, 63 | Mountain trail start (west of village) |
| LOC_ValleyGate | 751, -422, 104 | Gate_DarkValley |
| LOC_VillageCenter | -80, 160, 64 | Village square |
| LOC_VillageEastGate | 106, 120, 63 | East gate (toward cliff path) |
| LOC_VillageEntrance | 0, 330, 46 | South entrance of the village |
| LOC_Vista_Dawn | 640, 0, 240 | Cutscene sunrise view east (aimed) |
| LOC_Vista_Prologue | -470, -60, 290 | Cutscene view over village (aimed) |
| LOC_Warehouse | -224, 68, 84 | Outside the warehouse breach (way in) |
| LOC_WarehouseInterior | -229, 56, 84 | Inside the warehouse |
| LOC_WarehouseMainDoors | -238, 66, 84 | Blocked main doors |
| LOC_ZarinaSpot | -48, 192, 61 | Zarina's position on the square |

## Key actors
- **Start:** `StartCube` (PlayerStart area at LOC_StartCube).
- **Gate:** `Gate_DarkValley` (single closed mesh; open it in story logic), pedestals `SM_GatePedestal_1`-`4`, rune jump steps `Rune_JumpStep_1-7`, crouch overhang `Rune_CrouchOverhang_*` (1.30 m clearance).
- **Crumbling ledge:** `CrumblingLedge_Piece_1`-`4` (separate slabs with box collision), fixed ramps `Cliff_LedgeFillStart`, `Cliff_LedgeFill`.
- **Side-street house:** `House_SideStreet_*` separate actors for the collapse.
- **Lighting:** `LM_LightingManager` (BP_LightingManager, folder Lighting). Set **Preset** (0 Morning Mist [default], 1 Dusk Fog, 2 Night Fog, 3 Post-Attack Fog) then call custom event **ApplyPreset**. Preset values are editable arrays on the actor (SunPitch, SunYaw, SunIntensity, SunColor, SkyIntensity, FogDensity, FogColor, VolFogExtinction). BeginPlay applies the current Preset.
- **Dark valley mood:** `PPV_DarkValley` (local post process), `LFV_Dark_*`, `PL_DarkGlow_*`.
- **Audio:** folder Audio: `AMB_ValleyWind` (global), `AMB_River_*`, `AMB_Village`, `AMB_Forest`, `AMB_HighWind_*`, `AMB_DarkDrone_*`. Sounds in /Game/HunzaValley/Audio are synthesized placeholders.
- **Boundaries:** `EdgeBlock_0-3` (invisible walls at the map edge), `EscBlock_000-248` (Env/Blockers/Escape, invisible walls ~42 m outside every path/area; Alt+C to see), Kill Z = -60 m.
- **Navigation:** `NAV_Village`, `NAV_Forest`, `NAV_DarkValleyPath`, `NAV_AmbushClearing`, `NAV_GatePlaza`, `NAV_BossArena` (folder Env/Navigation).

## Walking times (real game, 4 m/s)
| Leg | Time |
|---|---|
| Start cube -> village entrance | 96 s |
| Entrance -> village centre | 47 s |
| Centre -> warehouse | 43 s |
| Warehouse -> forest edge | 121 s |
| Forest loop (3 choke points + scare) | 168 s |
| Stash side path (there and back) | 47 s |
| Forest edge -> trail start | 110 s |
| Trail -> Baba's hut | 289 s |
| Hut descent -> village | 67 s |
| Village -> east gate | 92 s |
| Cliff path -> shrine | 115 s |
| Shrine -> gorge -> ambush clearing | 95 s |
| Clearing -> valley gate | 41 s |
| Gate -> boss arena | 20 s |
Whole route about 22 min.

## Notes for the story step
- The gate is closed and blocking by design; story logic must open it (or disable its collision) for the arena to be reachable.
- No NPCs, triggers, pickups, enemies or fires are placed. Shelter/hut fire spots exist as props only.
- NavMesh covers the areas above; trail and cliff path have no NavMesh (no AI planned there). Add volumes if needed.
- House_13's door leads into its collapse slab (interior not reachable from the door).
- Ambience sounds are synthesized placeholders; swap in real recordings in the AMB_ actors.
