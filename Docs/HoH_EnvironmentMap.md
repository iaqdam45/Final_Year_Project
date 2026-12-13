# HoH Environment Map: L_HunzaValley_New (updated 2026-12-13; original handoff 2026-12-07)

Level: **/Game/Maps/L_HunzaValley_New** (main menu New Game/Continue open it; the old /Game/Maps/L_HunzaValley is no longer used). Coordinates are in metres (Unreal cm / 100), +X east, +Y south, Z is world height.
All markers are empty TargetPoints in the Outliner folder **Locations**. Pick by label. Every marker carries its own name as a tag plus the shared tag **LOC_Marker** (BP_StoryManager falls back to the nearest LOC_Marker, with an on-screen warning, if a step's marker tag has no actor). Give any new marker both tags.

## Markers (42)
| Marker | X, Y, Z (m) | Purpose |
|---|---|---|
| LOC_AmbushClearing | 672, -275, 96 | Ambush clearing centre |
| LOC_AmbushEntry | 666, -261, 99 | Ambush clearing entry |
| LOC_AmbushExit | 679, -288, 97 | Ambush clearing exit |
| LOC_BabaHut | -266, -3, 124 | Baba Roshan's hut door |
| LOC_BossArena | 782, -523, 100 | Boss arena centre |
| LOC_CliffPathStart | 148, 123, 60 | Cliff ledge path start |
| LOC_CrumblingSection | 397, 119, 91 | Crumbling ledge (CrumblingLedge_Piece_1-4) |
| LOC_FirstApple | 172, 522, 22 | First apple pickup, near the footbridge |
| LOC_ForestEdge | -64, 94, 74 | Forest entry |
| LOC_ForestLog_1 | -70, 46, 79 | Crawl-under log choke point 1 |
| LOC_ForestLog_2 | -87, 16, 81 | Crawl-under log choke point 2 |
| LOC_ForestLog_3 | -46, 26, 78 | Crawl-under log choke point 3 |
| LOC_ForestScare | -74, -6, 86 | Scare clearing |
| LOC_ForestStash | -105, -25, 97 | Hidden stash at end of side path |
| LOC_GorgeEntrance | 592, -58, 116 | Gorge into the dark valley |
| LOC_HutCarvingWall | -260, -4, 122 | Blank back wall for the carving |
| LOC_HutDescent | -332, -80, 189 | Start of descent back to village |
| LOC_HutInterior | -260, -2, 122 | Inside the hut |
| LOC_KarimHouse | -134, 209, 65 | Karim's front door |
| LOC_Nightfall | -566, -51, 171 | Where night falls on the trail |
| LOC_Rockfall | 273, 141, 74 | Rockfall event spot |
| LOC_Rune_Crouch | 803, -438, 104 | Rune disc: crouch (behind overhang) |
| LOC_Rune_Fight | 700, -440, 104 | Rune disc: fight |
| LOC_Rune_Ledge | 722, -447, 110 | Rune disc: ledge (top of jump steps) |
| LOC_Rune_Open | 790, -415, 104 | Rune disc: open |
| LOC_Shelter_1 | -386, 180, 91 | Rock shelter 1 (fire pit) |
| LOC_Shelter_2 | -516, 98, 116 | Rock shelter 2 |
| LOC_Shelter_3 | -546, -13, 157 | Rock shelter 3 |
| LOC_SideStreetHouse | -159, 222, 74 | Side-street house (later collapse) |
| LOC_StaffAltar | 541, 53, 108 | Shrine altar (staff) |
| LOC_StartCube | 250, 600, 39 | Player spawn / awakening, snowy south bank |
| LOC_TrailStart | -200, 190, 65 | Mountain trail start (west of village) |
| LOC_ValleyGate | 751, -422, 104 | Gate_DarkValley |
| LOC_VillageCenter | -80, 160, 64 | Village square |
| LOC_VillageEastGate | 111, 128, 49 | East gate (toward cliff path) |
| LOC_VillageEntrance | 0, 330, 46 | South entrance of the village |
| LOC_Vista_Dawn | 640, 0, 240 | Cutscene sunrise view east (aimed) |
| LOC_Vista_Prologue | -470, -60, 290 | Cutscene view over village (aimed) |
| LOC_Warehouse | -120, 106, 70 | Outside the warehouse breach (way in) |
| LOC_WarehouseInterior | -122, 106, 70 | Inside the warehouse |
| LOC_WarehouseMainDoors | removed | Blocked main doors (not in L_HunzaValley_New)|
| LOC_ZarinaSpot | -48, 192, 56 | Zarina's position on the square |

| LOC_VillageOutskirts | -135, 185, 72 | (new) |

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


## 2026-12-13 adaptation to the new environment (L_HunzaValley_New)
The environment (terrain, buildings, fort) was replaced by the user and was NOT changed; story actors were moved onto it instead.
- **Collision:** Baba's house (folder babaRoshanHouse), the warehouse barn (folder barn, Circle_*) and the fort (fortFinal1_*) use one convex hull per mesh, so their insides are solid and the fort can't be climbed. Story moments were moved outside:
  - S07 warehouse: 3 food pickups, Note_Ledger and Claw_Wall_1-3 decals around the barn; LOC_Warehouse / LOC_WarehouseInterior on its east side.
  - S13 hut: LOC_BabaHut = north door; "inside" (LOC_HutInterior) is the porch area 6.9 m east of the door (must stay > DoorRadius 450 from the door); NPC_BabaRoshan, Hut_Carving note + Hut_CarvingPanel on the front wall, Hut_I_Fireplace_Light.
  - S16/S17 shrine: Staff_Altar (+Staff_Glow/Hum), LOC_StaffAltar, CP08 and Shrine_Inscription at the fort's west foot.
  - To use the interiors / fort top instead: set the meshes' Collision Complexity to "Use Complex Collision As Simple" and move those actors back.
- **Forest (S09):** the old forest area is unreachable on the new terrain; the step uses the new forest north of the village (LOC_ForestEdge, logs, scare, stash, CP03, Note_Hunter) with the 6 ForestFood_* pickups.
- **Trail (S12):** LOC_Shelter_1 moved to (-386, 180); CP04/CP05, TrailFood_2, Note_Traveler re-placed; each shelter has a Shelter_N_Fire.
- **Burning village (S15):** Burn_* fire groups sit on the new houses; FireHazard_0-4 on the streets; Collapse_Rubble_0-6 + Collapse_Fire_* (tag FallCollapse) across the lane west of the note; After_Smoke_1-6 for the epilogue.
