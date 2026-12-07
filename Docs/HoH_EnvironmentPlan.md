# HORIZON OF HUNZA: ENVIRONMENT BUILD PLAN (MASTER PROMPT)

> Saved verbatim from the user's brief (2026-12-06). Re-read at the start of every phase and after any crash.
> The Phase 1 layout plan (study results, map, table, asset list) is appended at the end of this file, under "PHASE 1 RESULT".

You are a senior Unreal Engine 5 environment artist, level designer and technical artist working on my game "Horizon of Hunza", set in the Hunza Valley in northern Pakistan. Build a NEW, full-fledged, realistic Hunza valley level for the whole game. Use my existing level GameLevel_Backup as the source of inspiration, assets and layout.

This prompt is ONLY about the environment. After it's finished, I'll give you a separate story prompt that adds NPCs, dialogue, triggers, pickups, enemies, puzzles, fires and cutscenes. Build the world so that story fits into it perfectly, but do NOT build any story logic now.

## HOW WE WORK (read carefully)
- The work is split into 8 PHASES. Do ONLY ONE PHASE at a time, starting with Phase 1 (planning only).
- When a phase is finished: save everything, send me a PHASE REPORT (format at the bottom) and STOP. Do NOT start the next phase until I tell you to.
- Before Phase 1: if you can write files, save this entire plan in the project as Docs/HoH_EnvironmentPlan.md. Re-read it at the start of every phase and after any crash.
- Save after every step so a crash never loses work.
- Work fast, but quality matters here: it must look like a real place.
- If you have Python editor scripting, use it for heavy work (heightmap generation, bulk placement). If something can't be done with your tools (e.g. sculpting, foliage painting), do everything else and give me short, exact manual steps for that part in the report.

## HARD RULES
- Do NOT modify, move or delete anything in GameLevel_Backup. It's my backup. Only read and copy from it
- Build everything in a NEW level: L_HunzaValley, saved in /Game/Maps/
- Use only assets already in the project (GameLevel_Backup's assets, other project content and the "Easy Snow" asset). Don't download anything. If something essential is missing, list it in the phase report
- NO story logic: no NPCs, dialogue, story triggers, pickups, enemies, puzzle logic, village fires or cutscenes
- Allowed: environmental VFX (river, snow, fog, shelter and hut fires), lights, ambience, and empty, clearly named location markers (Target Point actors called LOC_...) for the story step
- Story-related pieces that will get logic later (the gate, pedestals, crumbling ledge) must be SEPARATE actors, not merged into the landscape or other meshes
- Keep the World Outliner organized in folders: Env/Landscape, Env/Village, Env/Warehouse, Env/Forest, Env/Trail, Env/Hut, Env/CliffPath, Env/Shrine, Env/DarkValley, Env/Gate, Env/Arena, Env/Backdrop, Lighting, Audio, Locations

## STORY CONTEXT (what the world must support)
The player is a traveler who wakes up in the snow after a magical storm, near a Hunza village. The route through the game, in order:
1. AWAKENING SPOT: the START CUBE (player spawn) on a quiet snowy slope outside the village. A short path leads to the village, with a spot for the first apple about 30 s in
2. THE VILLAGE (the hub)
   - Entrance, a village center/square, the headman's house, and an EAST GATE leading out toward the cliff path
   - The village burns later in the story, so keep a clear street from the square to the east gate, plus one side street that a collapsed house can block later
3. THE WAREHOUSE: up a path past poplar trees from the village. A half-collapsed stone-and-wood building:
   - Caved-in roof with light shafts coming through
   - Main doors blocked by a fallen beam; the way in is through a broken side wall
   - Interior: smashed crates, torn grain sacks, frost, scattered tools
4. THE FOREST: north of the village
   - Dense trees, fog and a winding path
   - 3 natural choke points where crawl-under logs will be placed later. At each one the path narrows between rocks/trees so a log there can't be walked around
   - One side path to a hidden stash
5. THE MOUNTAIN TRAIL: from the village up into the high mountains to Baba Roshan's hut. Long, exposed, snowy switchbacks, with 3 shelters along the way (rock overhang + fire pit) and stone cairns marking the path
6. BABA ROSHAN'S HUT: a small stone-and-wood hut high in the mountains
   - Enterable interior: fireplace, rugs, herbs, and one clear wall for a carving
   - A faster descent path from the hut back to the village
7. THE CLIFF PATH: from the village's east gate along a cliff. Narrow ledges, a long drop, one 10–15 m section that will crumble later, and one spot for falling rocks
8. THE STAFF SHRINE: an ancient stone shrine at the end of the cliff path, with a rock/altar where the Staff will rest
9. THE DARK VALLEY PATH: from the shrine through a narrow gorge/pass in the ridge, so the dark valley feels like it's "on the other side of the mountains"
   - Darker and colder: twisted dead trees, black rock
   - An AMBUSH CLEARING (~30–40 m across, flat enough for enemy AI) with natural boundaries and 2 openings that can be sealed later
10. THE VALLEY GATE: a huge sealed stone gate set into the cliffs, with a flat plaza in front and 4 stone pedestals in a row. Around it, 4 spots for rune stones:
   - One in the open
   - One in an area big enough for a small fight
   - One under a low rock overhang that only a crouched player fits under
   - One on a ledge reached by a short jump path
11. THE BOSS ARENA: behind the gate. Dark ruins, an open circular area ~40–50 m across, pillars only at the edges, flat enough for the boss AI to move freely
Also: a high VISTA point overlooking the valley (for the opening cutscene) and a sunrise view over the peaks (for the ending).

## TARGET WALKING TIMES (measure the player's real walk speed and size the routes to match)
- Start cube → village entrance: ~1.5 min
- Village center → warehouse: ~45 s
- Village → forest edge: ~45 s, forest loop: ~2–3 min
- Village → trail start: ~30 s, trail → Baba's hut: ~4–5 min (shelters at roughly 1/4, 1/2 and 3/4)
- Hut → village via the descent path: ~1 min
- East gate → staff shrine (cliff path): ~1.5–2 min
- Shrine → ambush clearing: ~1–1.5 min
- Clearing → valley gate: ~45 s
- Gate → boss arena: ~20 s

## HUNZA REFERENCE (what it should feel like)
- Valley
  - A deep mountain valley with a milky grey-blue glacial river
  - Villages sit on raised terraces/alluvial fans above the river (like Karimabad)
  - Steep brown-grey mountain walls, scree slopes, gullies and cliffs
- Peaks: one huge iconic snow peak dominating the view (Rakaposhi-style), a needle-like rock spire (Ladyfinger-style), jagged snowy ridgelines and hanging glaciers. The valley must feel HUGE
- Village
  - Stone-and-timber houses with flat mud roofs, wooden beams and small windows
  - Stone walls and narrow stone alleys
  - Terraced fields with dry-stone retaining walls, irrigation channels along the slopes
  - Rows of tall poplars, apricot/walnut/apple orchards, apricots drying on rooftops, firewood stacks
  - An old fort/watchtower on a ridge above the village (Baltit-style) as a landmark
  - Optional: a wooden suspension bridge over the river as a landmark
- Season: late autumn turning into winter
  - Golden poplars, bare orchard trees, brown terraces and frost
  - Patchy snow in the village, more higher up, heavy snow on the trail and peaks
- Disaster aftermath: some broken houses, rockfall debris, fallen trees and snow drifts, but the village is still lived-in
- Dark valley: black rock, ash-grey snow, dead twisted trees, almost no color, oppressive
- Overall look: the game's established FOGGY, misty style

=====================================================
## PHASE 1: STUDY & LAYOUT PLAN (no building yet)
1. Study GameLevel_Backup: its layout, landscape, materials, buildings, props, foliage, lighting setup (BP_LightingManager and fog presets), Easy Snow usage, audio and World Settings (GameMode override, start cube, etc.)
2. Measure the player's walk and sprint speed
3. Write the layout plan into Docs/HoH_EnvironmentPlan.md and show it to me:
   - A top-down ASCII map of the whole level showing every location from the Story Context, the paths between them, the river, the ridges and the backdrop peaks
   - The layout follows the backup's layout idea (where the village and key areas are) and expands it into the full story route as a hub-and-spoke map: the village is the hub, with routes out to the warehouse, forest, mountain trail and cliff path
   - A table: location, approximate coordinates, elevation, distance from the previous location, estimated walking time
   - The landscape size and setup you'll use, and how you'll do the distant backdrop
   - Which backup assets you'll reuse for what, and anything that's missing
Do NOT create the level yet.

YOUR CHECK:
- The map makes sense and follows the story order
- Walking times are close to the targets
- The reused asset list looks right

=====================================================
## PHASE 2: NEW LEVEL, LANDSCAPE & VALLEY SHAPE
1. Create L_HunzaValley as an empty level (no World Partition unless the size truly needs streaming). Copy the World Settings from the backup (GameMode override etc.) so the player spawns and all mechanics work
2. Landscape: a playable area of about 2 × 2 km (e.g. 2017 × 2017 vertices at scale 100, adjusted to the plan) with sensible LOD settings
3. Shape a proper valley, either by sculpting or by generating a 16-bit heightmap with Python and importing it:
   - A river channel along the valley floor
   - The village on a raised terrace/fan above the river, with stepped terraces for fields
   - The mountain trail as switchbacks climbing the valley side to a high shelf for the hut
   - The east cliff: a steep wall with a natural ledge line for the cliff path, ending at a shrine platform
   - A ridge separating the main valley from the dark valley, cut by a narrow gorge/pass
   - The dark valley: lower and enclosed, with the ambush clearing, the gate cliff and the arena bowl
   - Natural mountain shapes: sharp ridges, erosion gullies, scree cones at the bases, cliffs. Use erosion/hydro-erosion and noise. NO smooth, blobby hills
4. Backdrop: huge distant peaks surrounding the playable area (a large low-res landscape or mountain meshes, no collision), including the iconic big snow peak and the needle spire, both visible from the village
5. Blockout: simple grey shapes at real scale for every building and landmark (houses, warehouse, hut, shrine, gate, arena pillars) to test scale and sightlines
6. Place the START CUBE (a cube actor named StartCube, hidden in game) at the awakening spot, with a PlayerStart on it
7. Place LOC_ Target Points for every location (full list in Phase 8)
8. Play and walk the whole route. Adjust the landscape until scale and walking times match the targets

YOUR CHECK:
- Press Play: you spawn at the start cube and can walk the whole route on the blockout
- It reads as a real valley: river, village terrace, steep walls, huge peaks all around, a gorge into the dark valley
- Walking times are roughly right, with no holes or stuck spots

=====================================================
## PHASE 3: LANDSCAPE MATERIAL, SNOW & RIVER
1. Landscape material (reuse or upgrade the backup's) with layers: Grass, Dry Grass, Dirt Path, Gravel/Scree, Rock, Cliff, Snow, Riverbank
   - Auto-blending by slope and height: rock on steep slopes, scree at cliff bases, dry grass and dirt on the valley floor, snow higher up
   - Painted layers for village paths and alleys, terraced fields, all trails and the riverbanks
   - Anti-tiling: macro variation, distance-based UV blending, noise breakup
   - Correct texture settings (normals and masks not sRGB, proper texture groups)
2. Easy Snow, used properly (read its documentation and example map first):
   - Patchy in the village, more on the trail, heavy on the peaks and the hut shelf, ash-grey in the dark valley
   - On top surfaces only, fading by height and slope, never on steep cliffs
   - One global snow amount parameter (Material Parameter Collection) for everything (reuse it if it already exists)
3. River: milky grey-blue glacial water with flow, foam around rocks and wet banks (Water plugin if enabled, otherwise a river mesh + material). Small streams and irrigation channels in the village if possible
4. Mountains: triplanar/world-aligned rock on cliffs so nothing stretches, layered rock colors, strong separation between rock and snow

YOUR CHECK:
- Paths and fields are painted, rock shows on slopes, snow follows height, with no visible tiling or stretching
- Snow looks natural, and the global snow parameter changes it everywhere
- The river looks and flows right

=====================================================
## PHASE 4: THE VILLAGE & THE WAREHOUSE
1. Replace the blockout with real assets (copy and reuse the backup's buildings and props, rearranged to the plan)
2. Village (Hunza style, see reference):
   - 10–15 stone-and-timber flat-roof houses (a few two-story), stone walls and narrow alleys
   - Terraced fields with dry-stone walls, irrigation channels, poplar rows, orchards
   - Apricots drying on some roofs, firewood stacks, carts, hay
   - A clear entrance, a village square, the headman's house and the east gate, plus the clear street and blockable side street from Story Context
   - The old fort/watchtower on the ridge above as a landmark
   - Storm damage: 2–3 partly collapsed houses, rockfall debris, a fallen tree, snow drifts. Still lived-in
3. Warehouse: built exactly as described in Story Context, with interior lighting for the light shafts. No food, notes or decals yet
4. All interiors must be enterable and big enough for a third-person camera. Doors and gaps comfortably bigger than the player capsule
5. Update the LOC_ markers for these areas

YOUR CHECK:
- The village feels like Hunza: flat roofs, terraces, poplars, orchards, apricot roofs, the fort/tower landmark
- Storm damage is visible, but the village is still lived-in
- The warehouse looks half-collapsed, and you can get in through the side wall
- No floating props, and you never get stuck on collisions

=====================================================
## PHASE 5: THE WILD LOCATIONS
Build each one as described in Story Context:
1. Forest
   - Dense trees (pines, poplars, junipers, willows: whatever fits from the project), undergrowth and the winding path
   - The 3 choke points (LOC_ForestLog_1/2/3), a side path to the stash (LOC_ForestStash) and a small clearing halfway (LOC_ForestScare)
   - Do NOT place the crawl-under logs
2. Mountain trail
   - Exposed snowy switchbacks, rocky outcrops, steep drops on one side, stone cairns along the path
   - 3 shelters (rock overhang + stone fire pit with fire VFX and light)
   - The point where night will fall (LOC_Nightfall)
3. Baba Roshan's hut
   - Exterior: chimney and warm window light
   - Enterable interior: fireplace (fire VFX + light), rugs, cushions, hanging herbs, shelves with jars, and one clear wall (LOC_HutCarvingWall)
   - The descent path back to the village
4. Cliff path
   - 1.5–2 m wide ledges along the east cliff, a long visible drop, wind-worn rock
   - The crumbling section (LOC_CrumblingSection) built from separate rock/ledge pieces
   - A falling-rocks spot (LOC_Rockfall)
5. Staff shrine: an ancient carved stone shrine/ruins on a platform, with the rock/altar (LOC_StaffAltar) and a dramatic view
6. Dark valley path
   - The narrow gorge through the ridge, then black rock, dead twisted trees, ash-grey snow, old ruins/bones if available
   - The ambush clearing, with openings at LOC_AmbushEntry and LOC_AmbushExit
7. Valley gate
   - A huge carved stone gate in the cliff: a separate closed mesh named Gate_DarkValley
   - The flat plaza with 4 plain stone pedestals in a row (SM_GatePedestal_1–4, no logic)
   - The 4 rune spots: LOC_Rune_Open, LOC_Rune_Fight, LOC_Rune_Crouch (crouch-only overhang), LOC_Rune_Ledge (short jump path)
8. Boss arena: a dark ruined circle ~40–50 m across, broken pillars and walls at the edges, a flat walkable center, and one dramatic backdrop (cliffs, a giant dead tree or a ruined archway)

YOUR CHECK:
- Every location exists, matches its description and is reachable
- The trail feels long and exposed, with 3 shelters
- The hut has a clear carving wall, and the descent path works
- The cliff ledges are walkable, with a scary drop
- The gorge makes the dark valley feel hidden behind the mountains
- The gate plaza has 4 pedestals and 4 stone spots, and the crouch overhang and jump ledge both work
- The arena is open and flat enough for the boss

=====================================================
## PHASE 6: FOLIAGE, DRESSING & VISTAS
1. Foliage (Foliage tool or procedural placement):
   - Valley floor and terraces: dry grass, shrubs, small rocks
   - Golden poplar rows along paths and fields, orchards around the village
   - Junipers and sparse trees on the lower slopes, almost nothing high up
   - Dead twisted trees and ash in the dark valley
   - NO grass or rocks on paths, and nothing blocking routes
2. Rocks and scree: big rocks and boulder fields on the slopes, scree at cliff bases. Big rocks have collision, small ones don't
3. Decals: dirt, wet patches, path edges, frost, cracks
4. Vistas and landmarks: the big snow peak, the needle spire, the fort/tower and the gorge are visible from key spots and help the player navigate. No empty horizons anywhere
5. Place LOC_Vista_Prologue (a high viewpoint over the village and valley) and LOC_Vista_Dawn (a sunrise view over the peaks)

YOUR CHECK:
- Dense, natural foliage, with nothing floating or growing through paths or buildings
- Landmarks are visible and the horizon is always filled
- Both vista points look great

=====================================================
## PHASE 7: LIGHTING, FOG & ATMOSPHERE
1. Bring the lighting setup from GameLevel_Backup into the new level: Directional Light, Sky Light, Sky Atmosphere, Volumetric Clouds, Exponential Height Fog, Post Process, and BP_LightingManager with its presets (Morning Mist, Dusk Fog, Night Fog, Post-Attack Fog). Re-tune them for the new valley. Default: Morning Mist
2. The game's FOGGY style:
   - Fog pooling in the valley and thinning with height
   - Volumetric fog with light shafts
   - Local fog volumes over the river, in the forest and on the trail
   - Peaks drifting in and out of the clouds
   - The space around the player stays readable for gameplay
3. Dark valley mood: a local Post Process Volume + local fog over the dark valley and arena (near-black, cold, desaturated, a faint sickly purple glow), so it's always oppressive there
4. Ambient snow: light falling snow Niagara at high altitude, plus subtle wind-blown spindrift off the distant ridges
5. Audio ambience zones (existing project sounds only): valley wind, river near the water, village (quiet), forest (creaks, distant birds), high-mountain wind, dark valley (low drone). List any missing sounds
6. Lumen GI and reflections tuned clean, with auto exposure clamped so it never pumps

YOUR CHECK:
- A foggy, misty Hunza look everywhere, with gameplay still readable
- Every lighting preset works in the new level
- The dark valley feels clearly darker and oppressive
- Ambience changes as you walk between areas

=====================================================
## PHASE 8: GAMEPLAY READINESS & HANDOFF
1. Collision: landscape, buildings, big rocks and tree trunks block. Grass, small rocks and small dressing don't. No invisible bumps on paths
2. Boundaries: the player can't leave the playable area (natural blockers like cliffs and steep slopes, plus invisible Blocking Volumes). Set Kill Z below the cliffs
3. Navigation: NavMeshBoundsVolumes over the village, forest, dark valley path, ambush clearing, gate plaza and boss arena. The NavMesh must be green on all walkable paths
4. Walk test: play the whole route from the start cube to the boss arena and fix every stuck spot, gap, floating object and unclear path. Report the real walking time of each section
5. Performance: Nanite on static meshes where possible, foliage cull distances, landscape LOD, sensible shadows. Report FPS in the village, forest, trail, dark valley and arena (target a stable 60 FPS at 1080p)
6. Final LOC_ markers:
   - Start and village: LOC_StartCube, LOC_FirstApple, LOC_VillageEntrance, LOC_VillageCenter, LOC_ZarinaSpot, LOC_KarimHouse, LOC_VillageEastGate
   - Warehouse and forest: LOC_Warehouse, LOC_WarehouseInterior, LOC_ForestEdge, LOC_ForestLog_1/2/3, LOC_ForestStash, LOC_ForestScare
   - Trail and hut: LOC_TrailStart, LOC_Shelter_1/2/3, LOC_Nightfall, LOC_BabaHut, LOC_HutInterior, LOC_HutCarvingWall, LOC_HutDescent
   - Cliff path and shrine: LOC_CliffPathStart, LOC_CrumblingSection, LOC_Rockfall, LOC_StaffAltar
   - Dark valley: LOC_GorgeEntrance, LOC_AmbushEntry, LOC_AmbushClearing, LOC_AmbushExit
   - Gate and arena: LOC_ValleyGate, LOC_Rune_Open, LOC_Rune_Fight, LOC_Rune_Crouch, LOC_Rune_Ledge, LOC_BossArena
   - Cutscene views: LOC_Vista_Prologue, LOC_Vista_Dawn
7. Make it the game level: the main menu's New Game/Play opens L_HunzaValley. Only change the level reference, nothing else
8. Write Docs/HoH_EnvironmentMap.md for the story step: the level name, every LOC_ marker with its location and purpose, key actor names (StartCube, Gate_DarkValley, SM_GatePedestal_1–4, crumbling ledge pieces, lighting presets), the walking times, and notes on anything the story step should know

YOUR CHECK:
- A full walk from the start cube to the arena works with no stuck spots, and you can't leave the map
- The NavMesh is green where NPCs and enemies will walk
- FPS is acceptable everywhere
- New Game from the main menu opens the new level
- Docs/HoH_EnvironmentMap.md exists and lists all markers

=====================================================
## PHASE REPORT FORMAT (after EVERY phase)
1. Done: what you built or changed (short)
2. Assets: new or changed asset names, and where things are placed
3. How to check: where to go in the level to see the work
4. Checklist: the phase's YOUR CHECK list with PASS/FAIL from your own test
5. Manual steps: anything I must do by hand
Then STOP and wait for my command.

START NOW: save this plan to Docs/HoH_EnvironmentPlan.md (if you can), then do PHASE 1 ONLY.


=====================================================
=====================================================
# PHASE 1 RESULT: STUDY & LAYOUT PLAN (2026-12-06)

Nothing was built or changed in this phase. GameLevel_Backup was opened read-only and closed without saving.

## 1. What GameLevel_Backup contains (study)

| Area | Finding |
|---|---|
| Level type | Classic level, **not** World Partition. 731 actors. |
| Landscape | `Landscape2`, 71 components, about **693 × 504 m**, heights −21 to +170 m. Material `/Game/HunzaEnv/Materials/MI_Hunza_Landscape` (parent `M_Hunza_Landscape`). Paint layers: AutoMaterial, A (field soil), B (river stones), C (snow), D (dirt path), E (rock). RVT volumes `HZ_RVT_Landscape` and `HZ_RVT_Height`. |
| Layout | A mostly flat valley floor (about 0 m) with tall rock spires and ridges along the edges, and a shallow low channel running north to south (an empty water-brush manager, so no actual water). |
| Village | About 25 buildings at x −30…+38 m, y +70…+128 m (world cm ÷ 100): `abandoned_house` (Fab), `-LOD0_hut_004`, `Icosphere` (mud house), a barn from the `Barntextured` kit, fences, and bare `barrenTree` trees. Two thatched straw huts to the west (−157, +21) and (−200, −21). |
| Start | The `Cube` at (209, 98, 1.4) is about 180 m **east** of the village (the start-cube idea). The `PlayerStart` itself is inside the village at (27.5, 104.5). |
| Fort | About 270 actors at (−308, −167), in the south-west. **Their meshes are now missing**: the "Fort Textured" commit replaced `/Game/assets/fortt` with `/Game/assets/TexturedFort`, so the backup's fort is invisible. I have not touched it. |
| Blockers | 77 invisible `noCollider_C` box blockers along the village and the start approach. |
| Gameplay actors | `NPC_Karim`, `NPC_Nasreen`, `NavMeshBounds_Village`. The story step will handle these; they will **not** be copied. |
| Lighting | Golden hour: sun 100 000 lux, pitch −11, yaw −178. SkyAtmosphere ground at −2.4 km. VolumetricCloud. Height fog 0.025 / falloff 0.45, volumetric on (start 15 m, distance 150 m). Two LocalFogVolumes. `PPV_Gameplay` and `PPV_Cinematic` (disabled). 5 CineCameras and `LS_Hunza_Flythrough`. |
| **BP_LightingManager** | **Does not exist**, either in the backup level or anywhere in the project. There are no fog presets (Morning Mist / Dusk Fog / Night Fog / Post-Attack Fog) anywhere. |
| Easy Snow | Material-only: MPC `/Game/EasySnow/System/MP_WF_WorldData` "Snow Amount" (0.8), used by `M_Hunza_Landscape` and `M_Hunza_RockSnow`. No falling-snow actor in the backup. |
| Foliage | MWAM GrassC ×4059, Elderberry bushes ×2498, small volcanic boulders ×1173, DZ Columnar Aspen ×194, Cork Oak ×73, barrenTree ×38, DZ Pine ×17, dead trunk ×9. 162 Megascans rock clusters. 27 decals. |
| Audio | **None** in the level. |
| World Settings | GameMode override `BP_ThirdPersonGameMode` (pawn `BP_HorizonPlayer`, controller `BP_ThirdPersonPlayerController`). Kill Z at the default (−10 485 m). |

## 2. Player measurements (real test run, injected input, 2026-12-06)

| Value | Measured | Design rule used in this plan |
|---|---|---|
| Walk speed | **4.0 m/s** (MaxWalkSpeed 400) | All route lengths = target time × 4 m/s |
| Sprint | **6.0 m/s** for about **10 s** (stamina 100, drains 10/s), then regen 5/s (20 s to full) | Sprinting players finish routes about 15 % sooner. Fine. |
| Capsule | radius 0.32 m, height 1.52 m | Doors ≥ 1.6 m wide and ≥ 2.4 m tall, rooms ≥ 6 × 6 m, ceilings ≥ 3.5 m (camera) |
| Crouch | crouched height 1.10 m (crouch is enabled) | **Crouch-only overhang clearance 1.20 to 1.35 m** |
| Jump | 500 cm/s, so apex about 1.27 m and about 1 s in the air | Jump-path gaps 1.5 to 2.5 m, step-ups ≤ 0.9 m |
| Walkable slope | max 44.8°, step height 45 cm | Paths ≤ 25°. Boundaries meant to be unclimbable ≥ 50°. |

## 3. Layout concept

The plan follows the backup's idea: the village sits in the middle of the valley, the player arrives from the east side and walks in, and the fort stands on high ground west of the village. It grows into a real Hunza geography:

- A **glacial river** runs west to east along the south of the map. East of the village it cuts a **deep gorge**.
- The **village** sits on a raised alluvial fan north of the river (like Karimabad), with stepped **terraced fields** going down to the riverbank.
- The awakening **start** is on the snowy, shaded **south bank**, south-east of the village. The opening walk crosses the river on a **wooden footbridge** (the optional landmark), then climbs to the village's south entrance.
- **Hub and spokes** from the village square:
  - Warehouse: north-west, uphill past a poplar row.
  - Forest: north, in a side valley.
  - Mountain trail: west, switchbacks up the west mountain face to Baba's hut shelf. The fast descent comes straight back down past the fort.
  - Cliff path: from the east gate along the north wall of the river gorge.
- The cliff path ends at the **staff shrine** on a promontory. From there a **narrow gorge** cuts north through a ridge into the hidden **dark valley** in the north-east: ambush clearing, then valley gate, then boss arena.
- **Landmarks**:
  - The Baltit-style fort on a spur above the village.
  - A huge Rakaposhi-style snow peak in the backdrop to the **south**, seen across the river from the village.
  - A Ladyfinger-style needle spire to the **north-north-west**, above the fort.
  - Jagged snowy ridges all around, with a low notch in the **east** for the sunrise.

### Top-down map (north up, X = east, Y = south as in Unreal)

```
        N (-Y)
        ^          x = -1000 m                                              x = +1000 m
 -1000 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^N^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -950 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -900 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -850 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -800 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -750 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -700 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -650 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  -600 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,                          ^^^^^^  %%%%%%%%%%%%% ^^^^|
  -550 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,                          ^^^^^^  %%%%%%%%%%%%% ^^^^|
  -500 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,                          ^^^^^^^ %%%%%%%%B%%%% ^^^^|
  -450 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,       TTTTTTTTTTT        ^^^^^^^ %%%%%%%V%%%%% ^^^^|
  -400 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,      s....l....TT         ^^^^^^ %%%%%%..%%%%% ^^^^|
  -350 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,,     TT..TTTTTcTT         ^^^^^^ %%%%%.%%%%%%% ^^^^|
  -300 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,,     TT.TTTTT..TT         ^^^^^^ %%%%X.%%%%%%% ^^^^|
  -250 |^^^^^^^^,,,,,,,,,,,,,,,,,,,,,,     TTTlTT...TT           ^^^^^ %%%..%%%%%%%% ^^^^|
  -200 |^^^^^^^^,,,,,,,,,,,,,,,,,,,        TTT...lTTT            ^^^^^ %%..%%%%%%%%% ^^^^|
  -150 |^^^^^^^^,,,,,,                     TTTTf.TTT             ^^^^^^^..^^^^^^^^^^ ^^^^|
  -100 |^^^^^^^^,,,,,,     ......H..     F     .                  ^^^^^^.^^^^^^^^^^^ ^^^^|
   -50 |^^^^^^^^,,,,,,  .n.. P     ...        .                   ^^^^^.g^^^^^^^^^^^ ^^^^|
    +0 |^^^^^^^^,,,,,,   .3..        ..       .                    ^^^^.D            ^^^^|
   +50 |^^^^^^^^,,,,,,  .....         #W.#####.#######               :A.             ^~~~|
  +100 |^^^^^^^^,,,,,,   ..2.         ##...#K#######G::        :k::::||       ~~~~~~~~~~~|
  +150 |^^^^^^^^,,,,,,  ....          #####..C######## ::::r::::|||      ~~~~~~~~    ^^^^|
  +200 |^^^^^^^^,,,,,    ....1..........t...#..######               ~~~~~~~~         ^^^^|
  +250 |^^^^^^^^,,,,,                 ########..#####             ~~~~~              ^^^^|
  +300 |^^^^^^^^                      #########..###           ~~~~~           ***** ^^^^|
  +350 |^^^^^^^^                     ===========E..         ~~~~~        *********** ^^^^|
  +400 |^^^^^^^^                     ============= ...  ~~~~~~    ****************** ^^^^|
  +450 |^^^^^^^^                     ======        ~~~=~~~~************************* ^^^^|
  +500 |^^^^^^^^                      ~~~~~~~~~~~~~~~~*a**************************** ^^^^|
  +550 |^^^^^^^^    ~~~~~~~~~~~~~~~~~~~~~~~~***********...************************** ^^^^|
  +600 |~~~~~~~~~~~~~~~~~~~             *****************.S************************* ^^^^|
  +650 |~~~~~^^^                        ******************************************** ^^^^|
  +700 |^^^^^^^^                        ******************************************** ^^^^|
  +750 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  +800 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  +850 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  +900 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
  +950 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
 +1000 |^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^|
        1 char = 25 m east-west, 1 row = 50 m north-south. Origin (0,0) = landscape centre.
```
Backdrop, outside the map: a Rakaposhi-style snow massif about 7 km **south** (fills the view across the river) and a Ladyfinger-style needle about 4 km **north-north-west** (behind the fort). Jagged ridges surround everything, with a low notch to the **east** for sunrise.

Legend:
```
^  steep mountain walls / ridges (non-playable boundary)     ~  glacial river          =  terraced fields (south of village) / footbridge
,  west mountain face (trail switchbacks climb it)          #  village fan              *  snowy south-bank slope
T  forest side valley                                        %  dark valley (NE)         |  river-gorge cliff below the cliff path
.  paths and trails      :  cliff-path ledge
S start cube   a first apple   E village entrance   C village centre (square)   K Karim's (headman's) house
G east gate    W warehouse     F fort (Baltit-style)   f forest edge   l crawl-log choke points   c forest scare clearing   s hidden stash
t trail start  1 2 3 shelters  n nightfall point   H Baba Roshan's hut (fast descent: H to the village past F)
r rockfall spot   k crumbling section   A staff shrine / altar   g gorge entrance   X ambush clearing   V valley gate   B boss arena
P Vista_Prologue (high viewpoint)   D Vista_Dawn (sunrise view)
```

## 4. Location table (planned positions, adjusted in Phase 2 against the real terrain)

Coordinates are in metres from the landscape centre (Unreal cm = m × 100; +X east, +Y south). Elevation is metres above the river at the village (river surface ≈ world Z 0). "From previous" is the **path** length, not the straight line. Times are at the measured 4 m/s walk.

| # | Location (LOC_ marker) | X, Y (m) | Elev (m) | From previous | Walk time | Target |
|---|---|---|---|---|---|---|
| 1 | Start cube (LOC_StartCube) | 250, 600 | 38 | n/a | n/a | n/a |
| 2 | First apple (LOC_FirstApple) | 172, 522 | 22 | 113 m from start | 28 s | ~30 s ✔ |
| 3 | Footbridge over the river | 168, 505 → 152, 440 | 18–22 | 65 m span | n/a | n/a |
| 4 | Village entrance (LOC_VillageEntrance) | 0, 330 | 48 | **383 m from start** | **96 s** | ~1.5 min ✔ |
| 5 | Village centre / square (LOC_VillageCenter) | −80, 160 | 60 | 188 m | 47 s | n/a |
| 6 | Karim's house (LOC_KarimHouse) / Zarina (LOC_ZarinaSpot) | −112, 112 / −48, 192 | 64 / 60 | on the square | n/a | n/a |
| 7 | Warehouse (LOC_Warehouse, LOC_WarehouseInterior) | −222, 62 | 86 | **173 m from centre** | **43 s** | ~45 s ✔ |
| 8 | Forest edge (LOC_ForestEdge) | −20, −150 | 108 | **183 m from the north exit** | **46 s** | ~45 s ✔ |
| 9 | Forest loop: Log 1, Scare, Log 2, Stash fork, Log 3 | (22, −219), (94, −371), (4, −409), (−57, −356), (−62, −264) | 115–160 | **676 m loop** (stash side path +95 m) | **169 s** | 2–3 min ✔ |
| 10 | Trail start (LOC_TrailStart) | −200, 190 | 62 | **124 m from centre** | **31 s** | ~30 s ✔ |
| 11 | Shelters 1 / 2 / 3 (LOC_Shelter_1–3) | (−475, 195), (−517, 107), (−548, −10) | 95 / 135 / 170 | at 25 / 50 / 75 % of the trail | n/a | ¼, ½, ¾ ✔ |
| 12 | Nightfall point (LOC_Nightfall) | −566, −51 | 180 | 82 % of the trail | n/a | n/a |
| 13 | Baba Roshan's hut (LOC_BabaHut, LOC_HutInterior, LOC_HutCarvingWall) | −380, −120 | 210 | **1112 m of switchbacks** | **278 s (4.6 min)** | 4–5 min ✔ |
| 14 | Descent to the village (LOC_HutDescent) | hut → −215, 40 | 210 → 80 | **230 m** (steep scree path, about 27°) | **58 s** | ~1 min ✔ |
| 15 | East gate (LOC_VillageEastGate) / cliff path start (LOC_CliffPathStart) | 112, 118 / 140, 122 | 64 / 66 | 196 m from centre (clear 6 m street) | 49 s | n/a |
| 16 | Rockfall (LOC_Rockfall) / crumbling section (LOC_CrumblingSection, 12 m) | 273, 141 / 397, 119 | 80 / 92 | at 35 % / 62 % of the cliff path | n/a | n/a |
| 17 | Staff shrine (LOC_StaffAltar) | 560, 50 | 112 | **467 m from the east gate** | **117 s** | 1.5–2 min ✔ |
| 18 | Gorge entrance (LOC_GorgeEntrance) | 592, −58 | 118 (pass top about 125) | 113 m | 28 s | n/a |
| 19 | Ambush clearing (LOC_AmbushClearing, 35 m across; LOC_AmbushEntry south, LOC_AmbushExit north) | 672, −275 | 96 | **345 m from the shrine** | **86 s** | 1–1.5 min ✔ |
| 20 | Valley gate (LOC_ValleyGate), plaza 40 × 30 m in front | 752, −437 | 104 | **181 m** | **45 s** | ~45 s ✔ |
| 21 | Rune spots: Open / Fight / Crouch / Ledge | (790, −415) / (705, −440) / (812, −450) / (725, −470, ledge +5 m) | about 104 | around the plaza | n/a | n/a |
| 22 | Boss arena (LOC_BossArena, 45 m circle, 30 m passage behind the gate) | 782, −523 | 100 | **91 m** | **23 s** | ~20 s ✔ |
| 23 | Vista_Prologue (camera spot, does not need to be reachable) | −470, −60 | 290 | n/a | n/a | n/a |
| 24 | Vista_Dawn (rock knoll above the shrine, looking east) | 610, 10 | 165 | n/a | n/a | n/a |

The full story route walks in about **18–19 minutes** at walking pace, plus the optional forest loop. Other details:

- **Village shape:** the clear street runs from the square straight east to the east gate (6 m wide). The blockable side street runs from the square south-west toward the terraces (3–4 m wide, one house beside it to collapse later).
- **Height logic:**
  - River 0 m.
  - Village terraces 40–80 m.
  - Forest valley 100–160 m.
  - Cliff ledge 66–112 m, with 70–100 m drops into the gorge.
  - Hut shelf 210 m.
  - Trail crest about 230 m.
  - Valley walls rise to 400–700 m inside the landscape.
  - Backdrop peaks reach several km.

## 5. Landscape and backdrop setup (Phase 2)

- **Landscape: 2017 × 2017 vertices at scale 100 (2016 × 2016 m, 1 m per vertex), 256 components (16 × 16).**
  - Python cannot create landscape components, but the project already has a landscape of **exactly this size**, `Landscape2` in `/Game/MWLandscapeAutoMaterial/Maps/LandscapeAutoMaterial_MountainRange_Example`.
  - I'll copy it into `L_HunzaValley` and overwrite its heights with my own heightmap through a render target (`landscape_import_heightmap_from_render_target`), the same method that built the main-menu terrain.
  - Z scale is about 250, which gives a ±640 m height range at about 2 cm precision.
  - **Fallback (manual, 1 minute):** Landscape mode → New → Import from File with the 16-bit PNG I generate. I'll give exact settings if the copy route fails.
- **Heightmap**, generated in Python. numpy is not available, so it's pure Python and nothing is downloaded:
  - Macro shapes: river channel, alluvial fan, terraces, west face, ridge + gorge, dark valley bowl, arena bowl.
  - Ridged noise, thermal erosion and droplet hydraulic erosion run at 1009², then are upsampled to 2017² with fine detail noise.
  - Spline-carved path beds: 3–6 m flat, ledge 1.5–2 m.
  - Shapes are sharp, with no blobby hills.
- **Not World Partition.** 2 km doesn't need streaming, and it matches the backup. Nanite landscape and LOD settings are tuned as in the backup pass.
- **Backdrop:**
  - Regenerate a procedural mountain ring mesh (the same tool that made `SM_Hunza_BackdropRange`), placed 2–25 km out with **no collision**.
  - It includes a hero Rakaposhi-style massif in the south, a Ladyfinger-style needle in the north-north-west, hanging-glacier ridges, and an east notch for sunrise.
  - Mid-distance `SM_MWAM_MountainA/B` (Nanite) fill the gaps.
  - Material `M_Hunza_Backdrop` with snow from the global Snow Amount.

## 6. Asset reuse plan

| Use in L_HunzaValley | Asset(s) | Note |
|---|---|---|
| Landscape material | `/Game/HunzaEnv/Materials/M_Hunza_Landscape` (+MI, RVT setup) | Upgrade it to the 8 layers in Phase 3. |
| Rock / cliff / mountain meshes | Megascans `Tundra_Icelandic_Rock_*` (dark volcanic, great for the dark valley), `Limestone_Rocks_*` (main valley), `Tundra_Rocky_Ground`, `SM_MWAM_Stone*`, `boulder_01`, `namaqualand_boulder_02`, with `MI_Hunza_Rock_*` (`M_Hunza_RockSnow`) | Big ones get collision, small ones don't. |
| Snow | Easy Snow MPC `MP_WF_WorldData` "Snow Amount" (global knob, reused) via `MF_Hunza_Snow`; `N_EasySnow_BP_Game` / `BP_EasySnow_Games` for falling snow; `SM_MWAM_Snow*` drift meshes | Its default will not be changed (shared with other maps). |
| Village houses | `Fab/abandoned_house` (stone house; also the collapsed houses), `assets/house/hut/-LOD0_hut_004`, `assets/house/house/Icosphere` (mud house), `Barntextured` kit (timber), `strawhut` beams/columns/lintels | Hunza **flat mud roofs** don't exist as assets. I'll kitbash flat roofs (slabs + timber beam ends) onto the stone houses. |
| Fort / watchtower | `/Game/assets/TexturedFort/fortFinal1_*` (16 meshes) + `MI_Hunza_Fort_*` | Replaces the backup's broken fort. |
| Warehouse | `abandoned_house` shell + `Barntextured` timber beams + stone pieces | Caved-in roof, beam across the doors, broken side wall. |
| Baba's hut | `-LOD0_hut_004` or `abandoned_house` (small) + `stone_fire_pit_4k` hearth, `ceramic_pot_4k` jars, `strawhut` timber | Interior must be big enough for the camera. |
| Shelters | Megascans overhang rocks + `stone_fire_pit_4k` | n/a |
| Shrine / ruins / arena pillars | `/Game/assets/shrine1` stone pieces (cubes, cylinders, planes), `Glowing_Sword_in_a_Stone` rock base (altar stone only), Easy Snow demo `Tile_10MPillar` | The shrine kit is Japanese-styled. I'll use only its plain stone parts. |
| Valley gate | `/Game/assets/door/large_castle_door_frame/left/right` (scaled up) inside carved cliff rock → **Gate_DarkValley** (separate actor) | Pedestals `SM_GatePedestal_1–4` are kitbashed from stone blocks, as separate actors. |
| Footbridge | `strawhut` timber + LevelPrototyping planks / `shrine2/Rope` | Kitbashed. |
| Fences / walls | `medival_modular_fence`, dry-stone walls kitbashed from rocks | n/a |
| Poplars (golden) | `DZ_Trees/Aspen/SM_Columnar_Aspen_1` (columnar = poplar shape) + golden-leaf MI from `MI_HZF_Aspen_*` | n/a |
| Orchards (apricot/walnut/apple) | `DZ_Trees/Cork_Oak` (leafy) + `trees/tree2/barrenTree` (bare winter trees) | No true fruit-tree mesh exists. |
| Forest | `DZ_Trees/Pine/SM_Pine_1`, Aspen, Cork Oak, Elderberry bushes, `dead_tree_trunk_02` (fallen trees) | There are no junipers or willows: pines and bushes stand in. |
| Dead trees (dark valley) | `barrenTree`, `dead_tree_trunk_02` with darkened MIs, `twig_4_max` | n/a |
| Grass / ground cover | `LGT_Hunza_DryTufts/GreenGrass/PathClutter/SmallStones`, `MI_Hunza_StrawGrass`, PN grass, MWAM grass | n/a |
| Decals | `MI_Hunza_Decal_Dirt/Wet/PathEdge` | n/a |
| Drying apricots, food | `pot_food/apricot_01_fbx`, `ceramic_pot_4k` | Apples are story pickups and will **not** be placed. |
| Lighting | Copy of the backup's sun, sky light, sky atmosphere, clouds, fog, PPV_Gameplay and LFVs | Retuned for Morning Mist. |
| River | **Water plugin is enabled**, so `WaterBodyRiver` with a milky grey-blue material; fallback is a river mesh + material | n/a |
| Wind sound | `/Game/MainMenu/Audio/SW_MM_WindAmbience` | The only ambience sound in the project. |

## 7. Missing or weak (needs your decision before the relevant phase)

1. **BP_LightingManager and its 4 fog presets don't exist** (in the backup or anywhere else in the project). Proposal: in Phase 7 I build a new environment-only `BP_LightingManager` with the presets Morning Mist / Dusk Fog / Night Fog / Post-Attack Fog. If it exists in another project of yours, tell me where.
2. **Fire VFX:** there is no fire particle or Niagara effect in the project (only the combat `P_WandFire` and Sevarog's green flames). Proposal: build a simple campfire Niagara system from the engine's built-in Niagara templates (engine content, not a download), with flickering lights. Fallback: flicker light + ember/smoke sprites.
3. **Ambient sounds:** there are no river, birds, forest creaks, village, fire or drone sounds, only my synthesized menu wind. Proposal: synthesize simple loops (river, fire crackle, low drone, high wind) the same way as the menu wind, or you import real recordings later.
4. **Props for the warehouse and hut:** there are no crates, grain sacks, tools, rugs, cushions, shelves, carts, hay or firewood stacks. Proposal: kitbash simple versions from basic shapes with existing materials. Real prop packs would look better.
5. **No Hunza-style flat-roof house mesh, no juniper/willow/walnut/apricot trees, no bones, no suspension bridge:** stand-ins as listed in the table above.
6. **Landscape paint layers:** Python cannot add new target layers to a landscape. If the 8 named layers (Grass, Dry Grass, Dirt Path, Gravel/Scree, Rock, Cliff, Snow, Riverbank) can't be made from the copied landscape's layers, Phase 3 will need a short manual step: create the layer infos in Landscape mode → Paint.
7. **The backup's fort is invisible** (missing meshes after the TexturedFort commit). It's not my change. It only matters if you still use GameLevel_Backup.
8. Main menu note for Phase 8: `WBP_MainMenu`'s play button currently opens `Lvl_ThirdPerson`. Only that level name will be changed.

## 8. Outliner folders

Env/Landscape, Env/Village, Env/Warehouse, Env/Forest, Env/Trail, Env/Hut, Env/CliffPath, Env/Shrine, Env/DarkValley, Env/Gate, Env/Arena, Env/Backdrop, Lighting, Audio, Locations.


=====================================================
# PHASE 2 RESULT: NEW LEVEL, LANDSCAPE & VALLEY SHAPE (2026-12-06)

## What exists now in /Game/Maps/L_HunzaValley
- Classic level (no World Partition). World Settings GameMode = `BP_ThirdPersonGameMode` (same as the backup).
- **Landscape** `LS_HunzaValley` (Env/Landscape): 2017 × 2017 vertices, 1 m spacing, 256 components. Heights come from `Docs/HoH_Tools/gen_valley.py` (pure-Python heightmap: valley zones, ridged noise, thermal + droplet erosion, terraces, carved paths/platforms, river channel), imported through `RT_HV_HeightImport`. Material is still the grid (Phase 3).
- **Backdrop** (Env/Backdrop, no collision, Nanite, `MI_Hunza_Backdrop`): `BD_HV_BackdropRange` (mountain ring 1–28 km; Rakaposhi-style massif 8.6 km south, summit ≈ 6.2 km high; east notch for sunrise; river valley exits west and east) and `BD_HV_Needle` (Ladyfinger-style spire, ≈ 3.4 km high, 5.6 km NNW). The in-map ridges are lowered along two sight corridors so both peaks are seen from the village square.
- **Blockout** (grey cubes): 13 houses + side-street house + Karim's house, east gate, fort/tower, footbridge (Env/Village); hollow warehouse with a 4 m gap in the side wall (Env/Warehouse); hollow hut with door + chimney (Env/Hut); 3 shelters with overhang + fire pit (Env/Trail); `CrumblingLedge_Piece_1–4` (Env/CliffPath); shrine plinth/altar/columns (Env/Shrine); `Gate_DarkValley`, gate frame, `SM_GatePedestal_1–4`, crouch overhang (1.30 m clearance), 7-step jump staircase to the rune ledge (Env/Gate); 9 arena pillars (Env/Arena).
- **StartCube** (hidden in game, no collision) + **PlayerStart** at (250, 600), facing the footbridge. 40 `LOC_` TargetPoints in Locations (full Phase 8 list).
- Lighting actors copied from the backup (Lighting folder). Sun temporarily at pitch −32 / yaw −150 so the blockout reads; Phase 7 retunes it.

## Walk test (real game, injected input, 4 m/s walk; 2 full runs)
| Leg | Time | Target |
|---|---|---|
| Start cube → village entrance | 96 s | ~1.5 min ✔ |
| Entrance → village centre | 47 s | n/a |
| Centre → warehouse | 43 s | ~45 s ✔ |
| Warehouse → (centre) → forest edge | 121 s | n/a |
| Forest loop (3 choke points + scare clearing) | 168 s | 2–3 min ✔ |
| Stash side path (there and back) | 47 s | n/a |
| Forest edge → trail start | 110 s | n/a |
| Trail → Baba's hut | 289 s | 4–5 min ✔ |
| Hut descent → village | 67 s | ~1 min ✔ |
| Village → east gate | 92 s | n/a |
| Cliff path → shrine | 115 s | 1.5–2 min ✔ |
| Shrine → gorge → ambush clearing | 95 s | 1–1.5 min (slightly long) |
| Clearing → valley gate | 41 s | ~45 s ✔ |
| Gate → boss arena | 20 s | ~20 s ✔ |
Whole story route ≈ 22 min of walking. 0 stuck spots and 0 falls on the final run (the gate's collision was switched off only inside the test, because the gate is closed by design).
Also tested: jump staircase → rune ledge reached; overhang blocks a standing player and lets a crouched player through to the back of the nook.

## Phase 3 result (2026-12-06, finished after the editor's GPU crash)
- **Landscape material** `/Game/HunzaValley/Materials/M_HV_Landscape` + `MI_HV_Landscape` on `LS_HunzaValley`, with RVTs `RVT_HV_Landscape`/`RVT_HV_Height` (volumes in Env/Landscape). Layers: Grass, Dry Grass, Earth, Dirt Path, Gravel/Scree, Riverbank, Rock, Cliff, Snow ground, Ash (dark valley).
- Auto-blend: scree, rock and cliff by slope (`*_SlopeStart_deg`), snow by height (`Snow_Line_m`, `Snow_Fade_m`) and slope (`Snow_SlopeMax_deg`), height-based blending between layers.
- "Painted" areas come from generated masks `T_HV_MaskA` (path, fields, riverbank, scree) and `T_HV_MaskB` (grass, extra snow, dark valley, wet), built from `layout.py` by `gen_masks.py`. They line up exactly with the layout, so no hand-painting or paint-layer infos are needed.
- Anti-tiling: near/far tile mix (`*_FarTile_m`, `MultiScale_FarTileMix`), two macro-variation scales, noise breakup. Rock and cliff are triplanar (`*_TriplanarSharpness`) with strata bands, so nothing stretches.
- **Snow:** the Easy Snow function `MF_HV_Snow` is driven by the existing global MPC `/Game/EasySnow/System/MP_WF_WorldData` → `Snow Amount` (currently 0.8). The same MPC already drives the backup level's snow.
- **River:** `SM_HV_River` (fitted to the channel by `gen_river2.py`), actor `Env_River_Main`, material `M_HV_GlacialRiver`/MI (Single Layer Water: milky grey-blue, two panning normals, foam at banks, shallows and rocks).
- Not done here: small village streams and irrigation channels. They move to Phase 4 (the terraces and channels are built together).

## Phase 4 result (2026-12-06): village & warehouse
- **Houses** (Env/Village/Houses): 15 Hunza flat-roof houses kitbashed from blocks with `M_HV_Kit` (triplanar; stone ground floor, mud-plaster upper, timber bands, joist ends, roof skylights, apricot trays). `KarimHouse` (2 storeys, balcony, on the square), `House_SideStreet` (separate actors, for the later collapse), `House_10` and `House_13` partly collapsed. Plus 10 `HouseX_`, 9 `HouseR_` (second row) and 8 `Annex_` sheds. Doors 1.8 × 2.3 m; door ramps (28°) where floors sit above the lane.
- **Lanes:** 413 dry-stone `CWall_` compound-wall segments with gate gaps. Clear 6 m street square → east gate; 3.5 m side street.
- **East gate** (`EastGate_*`): stone towers, timber lintel, flat roof, doors swung open, flanking walls. **Fort** (`Fort_*`, TexturedFort at 0.45) on the spur. **Footbridge** re-skinned in timber, with posts and end frames.
- **Fields:** 1,269 `TWall_` dry-stone retaining walls on the terrace risers; irrigation channels `Channel_TerraceTop`, `Channel_Fields`, `Channel_Street` (`MI_HV_ChannelWater`).
- **Trees:** 136 golden poplars (`MI_HV_Poplar_Leaves_*`), 95 bare orchard trees, 16 yard trees (bare + walnut stand-ins).
- **Storm damage:** `Rockfall_*` debris fan (one boulder through House_09), `FallenTree_Poplar`, `Ruin_House_01`, `Drift_*` snow drifts. **Props:** 13 firewood stacks, 8 hay piles, 2 carts.
- **Warehouse** (Env/Warehouse): stone lower / timber upper walls, two caved-in roof holes with hanging rafters and roof debris, main doors (SW end) blocked by a rubble bank + crossed beams, 3.2 m breach in the SE wall as the way in, shelves, smashed/intact crates, torn grain sacks, tools, frost patches. Lights: 2 spot shafts through the holes (volumetric scattering 6), cold fill light, `WH_LocalFog`.
- **LOC_ updated:** VillageCenter, KarimHouse (door), VillageEastGate, VillageEntrance, Warehouse (outside the breach), WarehouseInterior. **Added:** LOC_SideStreetHouse, LOC_WarehouseMainDoors.
- Build scripts: `Docs/HoH_Tools/phase4/`. Capsule-sweep walk test (r 34, half-height 76) passes on all village routes, all house doors, the breach → interior; the main doors block.

## Phase 5 result (2026-12-07): the wild locations (resumed after the editor crash of 2026-12-06)
- **Crash cause:** the first forest script never advanced its outer loop and kept spawning trees until the editor died. It is fixed and capped.
- **Rock collision (important, project-wide finding):** the Megascans rocks `SM_y*_tier_2` have no simple collision, so the player walked through them. Hunza Valley copies with collision are in `/Game/HunzaValley/Meshes/Rocks/SM_HV_*`, and the level's colliding rocks (162 actors in the village, forest and trail) now use them. The originals are untouched, so GameLevel_Backup is unchanged.
- **Forest** (Env/Forest): 946 pines, poplars, oaks and dead trees, plus undergrowth. The 3 choke points are rock squeezes about 2.5 m wide with hidden side blockers (`FBlock_*`), no logs. Stash nook, a clearing ringed with pines (LOC_ForestScare), 4 fog banks.
- **Trail** (Env/Trail): 3 shelters (rock back wall, pillar, overhang slab, stone fire pit, `M_HV_Fire` flame cards, flickering warm light, log seats, firewood), 5 m uphill of the path. LOC_Shelter_1–3 are in front of each fire. Cairns along the downhill edge, outcrops uphill, a tall cairn at LOC_Nightfall.
- **Baba Roshan's hut** (Env/Hut): built from the stone kit with a door toward LOC_BabaHut and a flat roof with joists. The chimney stack stands outside the east wall. Warm glowing windows (`M_HV_WindowGlow`). Inside: a fireplace with fire and light, shelves with jars and apricots, hanging herb bundles, embroidered rugs and cushions, a low table with pot and bread, a sleeping mat and chest. The back wall is left fully blank (LOC_HutCarvingWall). Interior materials are snow-free (`MI_HV_Kit_*_Int`). Cairns mark the descent, which is at most 33° steep.
- **Cliff path** (Env/CliffPath): the terrain was a V-trench with the outer side higher than the path. `cliffcut.py` re-cut it into a 2.3 m ledge with a 15–20 m drop on the outer side, and the heightmap was re-imported (backup: `Docs/HoH_Tools/T_HV_Heightmap_phase5.png`). Weathered outcrops sit in the wall, with overhang slabs, cladding on the drop face and scree below. Crumbling section: `CrumblingLedge_Piece_1–4` are separate rock slabs with box collision. Fixed ramps `Cliff_LedgeFillStart` and `Cliff_LedgeFill` join them to the ledge. LOC_Rockfall has loose boulders above, rubble and fallen rocks.
- **Staff shrine** (Env/Shrine): an ancient Buddhist-style ruin on a two-tier platform, with a pillar ring, two lintel gates, a carved niche wall and a broken stupa. The altar rock `Shrine_AltarRock` is at the vista edge, and LOC_StaffAltar sits on its top at z 112.27.
- **Dark valley** (Env/DarkValley): black rock (`MI_HV_Rock_Black_*`) along the slot gorge, which has a wedged-rock arch at the entrance and is at least 4.5 m wide. 150 dead twisted trees (`MI_HV_Kit_DeadWood`), black boulders, an ash-stone watch-post ruin. The ambush clearing is ringed with dead trees, rocks and a ruined wall arc, with openings at LOC_AmbushEntry (113°) and LOC_AmbushExit (297°). No bone assets exist in the project.
- **Valley gate** (Env/Gate): `Gate_DarkValley` is one merged closed mesh (`SM_HV_Gate_DarkValley`, carved double door with a rune emblem, pivot at the bottom centre). It stands in a carved frame sunk into the cliff with black rock, on a paved plaza. `SM_GatePedestal_1–4` are stone with base slabs. Rune discs are at LOC_Rune_Open/Fight/Crouch/Ledge. The jump path is `Rune_JumpStep_1–7` (0.79 m rises) and the crouch overhang is `Rune_CrouchOverhang_*` (1.30 m clearance).
- **Boss arena** (Env/Arena): a crater about 48 m across, floored with concentric flagstones and a carved centre. 8 broken carved pillars and a broken ring wall stand around the rim. Backdrop: a colossal half-fallen archway against the cliff, plus a giant dead tree.
- **Walk test** (capsule r 34 / hh 76, `phase5/v18_walk.py`): all routes pass. Forest loop and stash, trail to the hut door, all 3 shelters, hut door to the carving wall, descent, cliff path across the crumbling slabs, shrine steps to the altar, gorge to the clearing, the carved route to the plaza, and behind the gate through the curved corridor across the arena. The closed gate blocks. A standing player is blocked under the crouch overhang and a crouched one passes. The jump steps rise 0.79 m each (jump apex 1.27 m).
- Build scripts: `Docs/HoH_Tools/phase5/`.

## Phase 6 result (2026-12-07): foliage, dressing & vistas
- **Landscape grass** (M_HV_Landscape, group "07 Foliage (grass output)"): new LandscapeGrassOutput using `LGT_HV_DryTufts / GreenGrass / SmallStones / PathClutter` (copies of the LGT_Hunza_ types; originals untouched). New mask `/Game/HunzaValley/Terrain/T_HV_MaskC` (R = no-grass on paths, house and prop footprints; G = thinner in the settled village; B = path-edge band). Grass fades out between 135 and 215 m elevation and is excluded from snow, the dark valley, paths, banks and scree. Tunable: `Grass_FadeStart_m`, `Grass_FadeEnd_m`, `Grass_SettledDensity`, and the LGT_HV_ density values.
- **Foliage** (InstancedFoliageActor, `FT_HV_*` in /Game/HunzaValley/Foliage): ~3,930 shrubs, ~3,090 junipers, ~880 slope aspens (lower slopes only, almost nothing above 250 m), ~430 boulders in 90 boulder fields, ~29,600 scree pieces at cliff bases, plus dark valley dead trees (113), dead logs (91) and twigs (441). Big rocks and trees have collision; shrubs, scree, logs and twigs don't.
- **Trees as actors:** 115 golden poplars in rows along the paths (`Env/Village/Trees/Poplars`, `Poplar_P6_*`); 150 orchard trees in 5 orchards around the village (`Env/Village/Trees/Orchards`).
- **Decals** (`Env/<Area>/Decals`, `Decal_<Kind>_###`): path edges 516, dirt 134, wet 144, frost 72, cracks 8 and ash cracks 20. New materials are in /Game/HunzaValley/Decals: `MI_HV_Decal_Frost`, `M_HV_DecalCracks`, `MI_HV_Decal_Cracks(_Ash)`.
- **Horizon:** `BD_HV_BackdropSkirt` closes the sky gap between the landscape's square edge and the backdrop ring (it was visible through the east notch). `BD_HV_EastRidge_0–5` are mid-distance rock ridges that break up the smooth east valley. Both are in Env/Backdrop and have no collision.
- **Vistas:** `LOC_Vista_Prologue` at (-470, -60, 290) m, aimed at the village (yaw 29°, pitch -26°). `LOC_Vista_Dawn` at (640, 0, 240) m, aimed east along the river toward the eastern peaks (yaw 4.5°).
- **Sightlines** (traces from 12 LOC_ points): the snow peak can be seen from the village, its entrance, the forest edge, the trail and the hut. The fort can be seen from the village centre, the forest edge and the trail start. The needle can be seen from the village centre and entrance. The gorge can be seen from the shrine. Three new poplars and one Phase 4 poplar that blocked these sightlines were removed.
- **Walk tests:** all village routes and doors, all Phase 5 routes and the fort approach pass. The fix: `Drift_03/05/07/09` (Phase 4 snow drifts against doorways) are now walk-through, with no collision. **Known issue:** House_13's door leads into its collapsed slab (`House_13_036`, Phase 4 storm damage), so the interior isn't reachable from that door.
- Scripts: `Docs/HoH_Tools/phase6/`.

## Phase 7 result (2026-12-07): lighting, fog & atmosphere
- `BP_LightingManager` (/Game/HunzaValley/Blueprints, actor `LM_LightingManager` in Lighting) is new (none existed). Presets: 0 Morning Mist (default), 1 Dusk Fog, 2 Night Fog, 3 Post-Attack Fog. Set Preset, then call ApplyPreset; BeginPlay applies it.
- Height fog pools in the valley (actor at 50 m, falloff 0.25, thin high second layer), with volumetric fog and sun light shafts. Clouds were lowered to 2.6–5.6 km so the peaks go in and out of them.
- Local fog: `LFV_River_*` (16), `LFV_Trail_*`, `LFV_Dark_*`, plus the existing forest LFVs. Dark valley: `PPV_DarkValley` (desaturated, cold purple tint, darker), `PL_DarkGlow_*` faint purple glow.
- Snow: `FX_Snow_*` (EasySnow BP) at the trail, hut, cliff and shrine; `FX_Spindrift_*` on distant ridges.
- Audio: synthesized loops `SW_HV_River/HighWind/DarkDrone/Forest/Village` + the existing `SW_MM_WindAmbience`; `AMB_*` actors in Audio.
- Exposure clamped to EV 11.4–12.4 (slow adaptation), Lumen GI and reflections (final gather 1.5). Scripts: Docs/HoH_Tools/phase7.

## Phase 8 result (2026-12-07): gameplay readiness & handoff
- Kill Z -60 m; `EdgeBlock_0-3` invisible walls at the map edge (Env/Blockers). `NAV_*` NavMeshBoundsVolumes (Env/Navigation); NavMesh paths verified between village, forest, gorge, ambush, gate and runes.
- FPS: 60 (editor frame cap) in village, forest, trail, dark valley and arena (p95 18 ms), measured at the editor's Low scalability with grass on.
- WBP_MainMenu Open Level -> `L_HunzaValley` (only the level name changed). All 42 LOC_ markers present. Handoff: Docs/HoH_EnvironmentMap.md. Scripts: Docs/HoH_Tools/phase8.

## Escape-proofing pass (2026-12-07)
- Problem: only the 4 map-edge walls existed. A terrain reachability test (player walkable angle 44.77°, 1.1 m jump-up) showed the player could leave along the river valley to both map edges, up the NW side valley, above the forest, around the switchback trail and along the gorge floor east of the shrine (map before: `HoH_Tools/escape/g0.png`, red = reachable and more than 40 m from any path or area).
- Fix: 249 invisible walls `EscBlock_000-248` (Env/Blockers/Escape) along the line 42 m outside every path, platform and area (village fan, terraces, forest valley, dark basin). Hidden in game and not rendered (Show > Collision, Alt+C, to see them). Collision is BlockAll except Camera and Visibility, so the camera doesn't snap on them; they don't affect navigation. Each wall reaches 3 m below and 10 m above the ground along it.
- Checks: 0 escape areas left in the terrain test (`escape/gA.png`). No pits where a player could get stuck. 1,494/1,494 capsule sweeps across the walls hit them. 2,408 capsule sweeps along every story path and all LOC_ markers and the PlayerStart hit no wall.
- Limits: the test models terrain only (rocks, houses and foliage only block more). The checks were done with capsule sweeps in the editor, not by walking the character in game.
- Re-run: `escape/walls.py 40 wA.json` -> `escape/reach2.py wA.json gA 43` -> `escape/place.py` (deletes and re-spawns EscBlock_*).
