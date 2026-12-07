# HORIZON OF HUNZA: STORY & GAMEPLAY IMPLEMENTATION PLAN (MASTER PROMPT)

You are a senior Unreal Engine 5 gameplay, level-scripting and UI developer working on my game "Horizon of Hunza", set in the Hunza Valley in northern Pakistan. All core mechanics AND the environment already exist. Your job is to turn them into a complete, playable story, from New Game to the end credits, following the script below EXACTLY.

## SPEED & TOKENS (very important)
- Work QUICKLY and keep everything SIMPLE: the simplest solution that works and feels good. No over-engineering, no extra features, no "future-proofing"
- Use as FEW tokens as possible:
  - Don't explain what you're about to do. Just do it
  - Don't print code, node graphs or file contents back to me unless I ask
  - Don't re-read files or assets you already know. Only read what the current phase needs
  - At the start of each phase, re-read ONLY that phase's section of the plan file, not the whole file
  - Batch actions together and avoid unnecessary tool calls and checks
  - Keep phase reports SHORT: bullet points, no long paragraphs
- Reuse existing assets and systems wherever possible. Fewer new assets = faster

## LEVEL & ENVIRONMENT
- Build the whole story in the level L_HunzaValley, NOT GameLevel_Backup (never modify the backup)
- Before Phase 1, read Docs/HoH_EnvironmentMap.md. Use its LOC_ markers and actor names for every location
- The environment is finished. Do NOT move, reshape or delete landscape, buildings, foliage or colliders. You MAY add story actors: triggers, pickups, props, decals, VFX, lights, blockers, sounds
- Pieces already built for the story (use them, don't duplicate them): StartCube, Gate_DarkValley, SM_GatePedestal_1–4, the crumbling ledge pieces at LOC_CrumblingSection, the shelter fire pits, Baba's hut interior with LOC_HutCarvingWall, and the dark valley local post process/fog

## HOW WE WORK
- The work is split into 10 PHASES. Do ONLY ONE PHASE at a time, starting with Phase 1.
- When a phase is finished: save everything, send me a SHORT PHASE REPORT (format at the bottom) and STOP. Do NOT start the next phase until I tell you to.
- Before Phase 1: if you can write files, save this entire plan in the project as Docs/HoH_StoryPlan.md.
- Save after every step so a crash never loses work.
- If something can't be done with your tools (e.g. Sequencer keyframes), do everything else and give me short manual steps for that part in the report.

## SETTINGS (I can change these)
- COMBAT_EXTRAS = YES: dodge roll, lock-on and a staff heavy attack (Phase 7)
- LORE_NOTES = YES: optional readable notes in the world
- Names: Bibi Zarina (female villager), Lambardar Karim (village headman), Baba Roshan (old hermit), The Jinn (boss). The player is a traveler (no name)

## EXISTING SYSTEMS: find and reuse them (names may differ)
- Player: BP_HorizonPlayer (my own character with retargeted animations). Spawns at the StartCube (hidden in game)
- Interaction system with my custom E icon (press and hold modes)
- Grid inventory (Tab) with food: Apple, Walnut, Apricot, Dragon Fruit. Eating restores health and is blocked at full health
- The Staff (Main Wand): BP_StaffPickup, player starts empty-handed, HUD staff symbol
- NPC system: BP_NPC_Base (mesh, dialogue lines, caption widget WBP_DialogueCaption, roaming)
- Damage system with hit effects and player death
- Boss: BP_EnemyBoss (Sevarog mesh, Behavior Tree)
- HUD: health/stamina bars, staff symbol, round minimap, compass with objective marker, objective text
- BP_LightingManager with fog presets (Morning Mist, Dusk Fog, Night Fog, Post-Attack Fog), Easy Snow and snow Niagara
- Main menu (New Game / Continue / Options / Credits / Quit). New Game opens L_HunzaValley
- Possibly an OLDER story system from earlier work (BP_StoryManager, E_StoryStep, story triggers, dialogue tables). If it exists, UPDATE it to this new story and remove or disable old content that no longer fits (zombie path, bridge repair, surviving guard, old wand placement, etc.). Leave nothing that conflicts
- Possibly a family / resource-giving (NFT card) system. If it exists, fire it on every food hand-in. Don't build one

## IF A SYSTEM IS MISSING
- Before Phase 1, check that EVERY system in the list above actually exists and works in L_HunzaValley (interaction, inventory, NPC system, dialogue captions, damage/death, staff pickup + equip, HUD, lighting manager, boss, main menu)
- In the Phase 1 report, list each system as: EXISTS / PARTLY WORKING / MISSING
- If a system is MISSING or broken, build or fix a simple, clean version of it during Phase 1, before any story work, following how my other systems are built (Blueprints, event-driven, editable in the Details panel)
- Never build a second copy of a system that already exists. Extend or fix the existing one instead

## GLOBAL RULES
- Don't break existing mechanics. Extend them
- NEVER softlock. Every objective must always be completable. A hand-in accepts what the player has if they somehow lack items
- No sequence breaking: soft blockers at key exits with a thought caption (e.g. "I should talk to Karim first.")
- ALL text (dialogue, captions, objectives, notes) must be editable without code, in Data Tables or arrays in the Details panel
- Cutscenes: input disabled, HUD hidden, letterbox bars, skippable (hold Space). During dialogue the HUD is hidden except the captions
- Tutorial hints: a small caption at the BOTTOM-CENTER, just above the dialogue caption area, with the key shown as a key icon (use the key actually bound in Enhanced Input). Each hint disappears when the player does the action, or after 8 s
- Player thoughts: short italic captions with speaker name "You", using the same caption widget
- Every objective has top-left objective text plus a marker on the compass and minimap, always pointing at the current target (use the LOC_ markers)
- Pacing target: ~40 minutes total. If a section runs long, use shortcuts or fade transitions. Never add filler

=====================================================
## PHASE 1: SYSTEM CHECK & STORY FOUNDATION
First: run the system check from "IF A SYSTEM IS MISSING" and build or fix anything missing.
Then build or upgrade the systems that every later phase uses:
1. BP_StoryManager in L_HunzaValley with E_StoryStep, in this order:
   S00_Prologue, S01_Awaken, S02_FirstPickup, S03_Inventory, S04_ReachVillage, S05_TalkZarina, S06_TalkKarim, S07_Warehouse, S08_ReportKarim, S09_Forest, S10_ForestHandIn, S11_ZarinaBaba, S12_MountainTrail, S13_BabaRoshan, S14_ReturnVillage, S15_VillageBurning, S16_StaffPath, S17_TakeStaff, S18_ToDarkValley, S19_Ambush1, S20_Ambush2, S21_GatePuzzle, S22_BossIntro, S23_BossFight, S24_Epilogue, S25_End
   - Functions SetStep, AdvanceStep and GetStep, plus a dispatcher OnStepChanged
   - Per-step data in a Data Table DT_StorySteps: objective text, marker target (LOC_ marker), lighting preset, ambience
2. World state: actors tagged by state (WS_Village_Normal, WS_Village_Burning, WS_Village_Aftermath, WS_Gate_Closed, WS_Gate_Open, etc.) are automatically shown or hidden (visibility + collision + activation) for the current step
3. Objectives: reuse the HUD objective text, with counter support ("(2/6)") and markers on the compass and minimap
4. WBP_TutorialHint, as described in Global Rules, with a ShowHint(Text, Key) function that hides on completion
5. Story dialogue on NPCs: extend BP_NPC_Base (don't replace it) with a StoryDialogues array, editable in the Details panel, of S_StoryDialogue:
   - RequiredStep, Lines, RequiredItems (ItemID → Count, optional), LinesIfMissingItems, RemoveItemsOnFinish, GiveItems (ItemID → Count), NextStep
   - If no entry matches the current step, the NPC uses its normal idle Dialogues
   - Story NPCs roam only within ~5 m, so markers stay accurate
6. Readable notes: BP_ReadableNote + WBP_NoteReader (parchment style, fade in, close with E or Esc), using the interaction system
7. Checkpoints and save:
   - BP_Checkpoint actors + a SaveGame SG_HoH that stores story step, checkpoint ID, player transform, health, inventory, has-staff and puzzle-solved
   - Death: death screen ("You have fallen" + Retry) → reload the last checkpoint with the full state, world state and lighting
   - Main menu: New Game deletes the save and starts S00. Continue loads the save, and is disabled if there is none
8. Cutscene helper PlayStoryCutscene(LevelSequence): letterbox, input lock, HUD hidden, fades, skippable, OnFinished
9. Travel helper TravelFade(Text, Destination): fade to black, optional centered text, teleport, fade in
10. Debug (development only):
   - A "Debug Start Step" dropdown on BP_StoryManager. Starting at any step sets up the correct inventory, staff, lighting, world state and checkpoint position
   - F9 skips to the next step
11. Starting state: remove the starting Apple given at BeginPlay (the first apple now comes from the ground in Phase 2). The player starts empty-handed, and staff attacks are impossible until the Staff is picked up

YOUR CHECK:
- The system check list: everything EXISTS or has been fixed
- Set Debug Start Step to a few different steps → Play → objective text, marker, lighting and world state match
- A test note opens and closes, and a test hint shows and hides
- Dying near a checkpoint → death screen → respawn with the correct state
- New Game starts fresh, and Continue loads the save

=====================================================
## PHASE 2: PROLOGUE & AWAKENING (S00–S04, ~3 min)
S00_Prologue: cutscene, 45–60 s, skippable. New Game starts here
- Night, from LOC_Vista_Prologue: a wide shot of the valley, a violent storm rolling over the peaks, lightning, snow, falling rocks near the village
- The player stumbles through the storm near the StartCube and collapses
- The camera tilts up to the clouds, where two burning eyes open inside the storm. Whisper caption (speaker "???"): "...Soon."
- Black → title card "HORIZON OF HUNZA" → fade into S01

S01_Awaken (CP01 at the StartCube)
- Morning Mist lighting. The player lies on the ground and plays a get-up animation (the best available one; otherwise a slow camera rise from the ground)
- You: "Ugh... my head. Where... where am I?"
- The player walks SLOWLY for the first ~10 s (injured: reduced walk speed, slight camera sway), then recovers to normal
- Movement hints in order, each after the previous one is done: Move (WASD) → Look (Mouse) → Sprint (Shift) → Jump (Space)
- Objective: "Follow the path"

S02_FirstPickup
- An Apple lies on the path at LOC_FirstApple with a soft glint
- Near it, the hint "Press E to pick up" (the existing interact icon also shows)
- On pickup → You: "An apple... I'd better keep it."

S03_Inventory
- Hint: "Press Tab to open your bag"
- On first open: "Food restores health. Eat it when you're hurt."
- On close → objective "Reach the village"

S04_ReachVillage
- Trigger at LOC_VillageEntrance → You: "A village! Maybe someone knows what happened here."
- CP02 → objective "Talk to the villagers" (marker on Zarina)

YOUR CHECK:
- New Game plays the prologue, and skipping works
- Get-up, slow walk, then the 4 movement hints in order
- Pickup hint → Tab hint → inventory hint
- The village trigger updates the objective

=====================================================
## PHASE 3: THE VILLAGE & THE WAREHOUSE (S05–S08, ~5 min)
Place Zarina at LOC_ZarinaSpot and Karim at LOC_KarimHouse using BP_NPC_Base with fitting meshes from the project. Add a few idle villagers around the village (tagged WS_Village_Normal) with short idle lines.

S05_TalkZarina
- Zarina: "You're alive! We thought no one could survive out there."
- Zarina: "Three nights ago the storm came down from the peaks. Not like any storm I've ever seen."
- Zarina: "The wind screamed like a living thing. Rocks fell, the fields froze, half our homes broke."
- Zarina: "And in the clouds... I swear I saw eyes. Burning eyes."
- Zarina: "Go to Karim, our Lambardar. He'll need an extra pair of hands."
→ Objective: "Talk to Lambardar Karim"

S06_TalkKarim
- Karim: "Zarina sent you? Good. We need every pair of hands we have."
- Karim: "The storm took everything. Crops, animals... we have almost no food left."
- Karim: "There's an old warehouse up the path, past the poplar trees. If anything survived, it's there."
- Karim: "Bring back whatever food you find. Quickly, the children are hungry."
→ Objective: "Search the old warehouse for food (0/3)"

S07_Warehouse (the building already exists at LOC_Warehouse)
- Add foreshadowing: black ash on the floor and huge claw marks on the walls and pillars (decals)
- On seeing the claw marks → You: "These marks... no animal is this big."
- 3 food items: 2 Walnuts + 1 Apricot (one on a high shelf, one behind crates, one in a dark corner)
- LORE_NOTES: storekeeper's ledger: "Night three. The goats won't stop crying. Something walks on the roof at night. Something heavy. I've locked the doors."
- At 3/3 → objective "Return to Karim"

S08_ReportKarim (hand-in, removes the 3 food items)
- Karim: "You found something? Good... You look pale. What did you see in there?"
- You: "Claw marks. Huge ones. And black ash everywhere."
- Karim: "...Keep that to yourself. People are scared enough."
- Karim: "This won't last the week. The forest north of the village still has fruit trees. Apples, apricots, walnuts... maybe even dragon fruit."
- Karim: "Bring back at least six. Go."
→ Objective: "Gather food in the forest (0/6)"

YOUR CHECK:
- Zarina → Karim → warehouse → Karim, in order. NPCs only advance the story at the right step
- Ash, claw marks and thought line. Counter goes from 0/3 to 3/3
- The hand-in removes the food and the objective switches to the forest

=====================================================
## PHASE 4: THE FOREST & BABA ROSHAN'S NAME (S09–S11, ~5 min)
S09_Forest (CP03 at LOC_ForestEdge)
- Denser fog, creaking wood, and faint whispers that grow louder deeper in
- Place fallen logs at LOC_ForestLog_1/2/3 with a low gap that can ONLY be passed crouched (capsule check)
  - At the first log: hint "Press Ctrl to crouch", then crawl under
  - The stash at LOC_ForestStash is reached past the last log
  - Use the existing crouch. If there isn't one, add a simple one (Ctrl, crouch animations, reduced capsule height)
- 9 food items placed (6 required): 3 Apples, 3 Apricots, 2 Walnuts, 1 Dragon Fruit (rare, in the stash). Extra food stays with the player
- Scare beat at LOC_ForestScare: the whispers peak, birds burst from the trees, two glowing eyes appear far off between the trees and vanish. You: "...Is someone there?"
- LORE_NOTES: a hunter's note pinned to a tree: "Don't follow the whispers. They know your name. They used my brother's voice."
- At 6/6 → objective "Bring the food to Karim"

S10_ForestHandIn (removes 6 food items, GIVES 2 Apples)
- Karim: "Six! You've done more for this village than you know."
- Karim: "Here, take two apples for yourself. Don't argue."
- Karim: "Zarina was asking about you. Go and see her."
→ Objective: "Talk to Bibi Zarina"

S11_ZarinaBaba
- Zarina: "Karim says you went into the forest. Did you hear them too? The whispers?"
- Zarina: "This is no ordinary storm. My grandmother told stories of a curse... of something that sleeps beyond the mountains."
- Zarina: "If anyone knows the truth, it's Baba Roshan. He has lived alone in the mountains longer than anyone remembers."
- Zarina: "His hut is high above the village, past the old trail. The way is hard, and the wind up there can kill."
- Zarina: "Take food. And whenever the wind gets too strong, find a fire and rest."
→ Objective: "Find Baba Roshan's hut in the mountains"

YOUR CHECK:
- The crouch hint appears at the first log, and the logs can't be passed standing
- The counter goes from 0/6 to 6/6, and the scare beat plays once
- The hand-in removes 6 and gives 2 Apples, and Zarina gives the Baba Roshan objective

=====================================================
## PHASE 5: THE MOUNTAIN & BABA ROSHAN (S12–S13, ~7 min)
S12_MountainTrail (CP04 at LOC_TrailStart)
- Blizzard
  - Heavy snow Niagara around the player and strong wind audio
  - A frost overlay at the screen edges that grows with exposure
  - Low visibility: Dusk Fog, getting heavier
- Cold damage through the EXISTING damage system: health drains while exposed (start at ~1 HP/s and tune it)
- On the first drain → hint: "The freezing wind is hurting you. Eat food from your bag to heal, and rest by fires to warm up."
- The 3 shelters at LOC_Shelter_1/2/3 get warmth volumes: no drain inside, slow regen, the frost fades. Shelter 2 is CP05
- 2–3 extra food items along the route
- Night falls at LOC_Nightfall: blend Dusk Fog → Night Fog over ~20 s. You: "It's getting dark... I have to keep moving."
- Tuning: a player who ignores food and shelters can die. A player who eats and rests survives with 1–2 food items left
- LORE_NOTES: a traveler's note at a shelter: "Baba Roshan's fire burns at the top of the trail. If the wind howls, rest. The mountain kills the impatient."
- Death → respawn at the last shelter checkpoint

S13_BabaRoshan (hut at LOC_BabaHut)
- The door interaction leads inside (no blizzard inside)
- Add the wall carving at LOC_HutCarvingWall: 4 symbols, SUN, MOUNTAIN, RIVER, EYE. It's interactable: "An old carving. Four symbols."
- Baba Roshan sits by the fire (sitting/idle animation, doesn't roam)
- Baba: "So the mountain let you pass. Sit, traveler. I've been expecting someone."
- Baba: "This storm is no accident. It is the curse of the Jinn."
- Baba: "Long ago he was sealed in a dark valley on the other side of these mountains. Now the seal is broken, and he wants this valley back."
- Baba: "The storms, the frozen fields, the whispers in the forest... all of it is his doing."
- Baba: "No blade or fire can harm him. Only the Staff can."
- Baba: "It was hidden at the old shrine, east of the village, past the cliff path. Go and take it."
- Baba: "And remember the carving on my wall. His gate opens only to the old order: first the sun that rises, then the mountain that guards, then the river that gives... and last, the eye that watches."
- Event: a huge roar from far away. Camera shake, the fire flickers, dust falls from the roof
- Baba: "That came from the village... He's there. GO!"
→ CP06 → Objective: "Return to the village!"

YOUR CHECK:
- Health drains outside, stops in shelters, and food heals. The frost overlay works, and you can die and respawn at a shelter
- Night arrives at the nightfall point
- Hut, carving, full Baba dialogue, roar event, new objective

=====================================================
## PHASE 6: THE FALL & THE STAFF (S14–S17, ~5 min)
S14_ReturnVillage
- Use the descent path from LOC_HutDescent. If it takes longer than ~60 s, use TravelFade("You rush down the mountain...") to the village outskirts. No blizzard on the way back

S15_VillageBurning
- World state WS_Village_Burning
  - Houses on fire (fire, smoke and ember Niagara), burnt props, glowing debris, orange fire light, Post-Attack Fog
  - ALL villagers hidden
- On arrival → You: "No... no, no... Where is everyone?!"
- Objective "Search the village". At LOC_VillageCenter, a note lies on the ground beside a glowing ember. Reading it (note reader) shows the scrawled words "HE HAS ARRIVED"
- After reading: a burning building collapses (camera shake, debris) onto the side street and blocks the way back. Objective: "Get out of the village!"
- A short escape (~30–45 s) along the clear street to LOC_VillageEastGate. Fire hazard volumes deal damage through the existing damage system
- CP07 at the east gate → Objective: "Find the Staff at the old shrine"

S16_StaffPath (cliff path from LOC_CliffPathStart)
- Night and wind
- Turn the existing ledge pieces at LOC_CrumblingSection into crumbling pieces: they fall ~1 s after the player steps on them, so the player has to sprint across
- Falling rocks at LOC_Rockfall, with shadows warning first
- Falling or dying → respawn at CP07

S17_TakeStaff
- Move the existing BP_StaffPickup to LOC_StaffAltar (remove any staff pickup placed earlier). The Staff sits embedded in the rock, glowing softly, with a humming sound
- LORE_NOTES: shrine inscription: "Held by the brave, the Staff remembers the light the dark forgot."
- Pickup uses the HOLD interaction → a huge magical effect: light pillar, shockwave, particles, camera shake, short slow motion
- The Staff is equipped and the HUD staff symbol appears (existing logic)
- Vision cutscene (skippable)
  - The camera flies over the mountains, through the gorge, past Gate_DarkValley and its 4 empty pedestals, to a shadowy figure with burning eyes that turns toward the camera
  - Whisper: "I see you..." → back to the player
- You: "The dark valley... that's where he is."
- A faint light trail from the Staff points toward LOC_GorgeEntrance for a few seconds
- CP08 → Objective: "Follow the Staff's light to the Dark Valley"

YOUR CHECK:
- The village is fully burning, no villagers, and the note reads "HE HAS ARRIVED"
- Collapse + escape with fire damage, and the checkpoint at the gate
- The crumbling ledge works and falling respawns correctly
- Hold pickup, magic effect, Staff equipped + HUD icon, vision cutscene, light trail

=====================================================
## PHASE 7: THE AMBUSH (S18–S20, ~4 min)
If COMBAT_EXTRAS = YES, add simple versions first (use existing input bindings if they exist):
- Dodge roll (Left Alt): costs stamina, ~0.4 s of i-frames, roll animation from the project
- Lock-on (Middle Mouse): the camera locks to the nearest enemy, switch targets with a mouse flick, auto-release on death or distance
- Heavy staff attack (hold Right Mouse): charge-up, costs stamina, more damage + knockback

S18_ToDarkValley
- Through the gorge (LOC_GorgeEntrance) into the dark valley. The existing local post process/fog gives the mood. Create a "Dark Valley" lighting preset only if it's needed for the lighting manager
- CP09 at LOC_AmbushEntry

S19_Ambush1: 3 Shades (at LOC_AmbushClearing)
- Shades are the Jinn's servants
  - Use the existing enemy AI if there is one
  - Otherwise create BP_Shade: a child of an existing character with a dark smoky material and glowing eyes, a simple chase + melee Behavior Tree, and the existing damage system
- They rise out of the fog around the player, and fog walls seal LOC_AmbushEntry and LOC_AmbushExit
- Hint: "Keep clicking Left Mouse Button to perform attack combos"
- If COMBAT_EXTRAS: then "Press Left Alt to dodge", "Press Middle Mouse to lock on", "Hold Right Mouse for a heavy attack"

S20_Ambush2: 4 Shades + 1 Brute
- A short pause → You: "More of them!" → second wave
- The Brute is bigger and slower, with heavy hits and more health
- 1–2 food items drop after wave 1
- After the waves: the fog walls dissolve → Objective: "Reach the gate of the Dark Valley"

YOUR CHECK:
- Shades spawn, chase and fight, with damage working both ways (NavMesh covers the clearing)
- The combo hint (and the extras hints) appear at the right moment
- Wave 2 with the Brute, and the area unlocks afterwards
- Dying respawns at CP09 with the waves reset

=====================================================
## PHASE 8: THE GATE PUZZLE (S21, ~3 min)
- CP10 at LOC_ValleyGate
- Use the existing Gate_DarkValley (sealed) and SM_GatePedestal_1–4. Add the interaction logic to the pedestals. Don't add new ones
- 4 rune stones (SUN, MOUNTAIN, RIVER, EYE, the same symbols as Baba's carving):
  - LOC_Rune_Open: in the open
  - LOC_Rune_Fight: guarded by 2 Shades
  - LOC_Rune_Crouch: under the low overhang
  - LOC_Rune_Ledge: on the ledge reached by the jump path
- Interact to pick up a stone. The player carries one at a time, shown in hand or as "Carrying: Sun Stone" on the HUD. Interact with a pedestal to place it, and again to take it back
- Correct order, left to right: SUN → MOUNTAIN → RIVER → EYE → the stones glow, a rumble and camera shake, Gate_DarkValley opens (short camera cut)
- Wrong order: the stones flash red, a shockwave knocks the player back (small damage), the stones return to their start spots, and 2 Shades spawn
- After 2 failures: You: "The old order... what did Baba Roshan say?" Then Baba's riddle line shows again as a caption
- Objective: "Open the gate. Place the stones in the old order"

YOUR CHECK:
- All 4 stones are reachable, and carrying and placing works
- A wrong order punishes and resets, with the hint after 2 failures
- The correct order opens the gate

=====================================================
## PHASE 9: THE JINN & EPILOGUE (S22–S25, ~7 min)
S22_BossIntro: cutscene, skippable
- The player walks into LOC_BossArena: dark ruins, swirling fog
- The Jinn (BP_EnemyBoss, placed in the arena) rises from the darkness. The camera slowly zooms into his face and burning eyes
- Jinn: "So... you have finally arrived."
- Jinn: "Then let the mountains watch you fall."
- The boss health bar appears with the name "THE JINN" (rename from Sevarog)

S23_BossFight (CP11 at the fight start; a retry SKIPS the intro)
- Keep the existing Behavior Tree. Add phases with minimal changes (health thresholds in the boss Blueprint or a Blackboard key):
  - Phase 1 (100–50%): existing attacks
  - Phase 2 (at 50%): a short roar. Jinn: "You think that stick can stop me?!" He summons 3 Shades and the fog thickens. Shades have a 50% chance to drop food
  - Phase 3 (at 20%): enraged. Jinn: "ENOUGH! This valley is MINE!" ~25% faster movement and attacks, glowing VFX, ground-hazard attacks (Sevarog's best AoE animation, e.g. Soul_Siphon)
- 2 food items placed at the arena edges
- Boss music, if the project has it

S24_Epilogue
- The Jinn is defeated: slow motion. Jinn: "You... cannot kill... a storm..." He bursts into ash and wind
- Cutscene from LOC_Vista_Dawn: the fog lifts and the sun rises over the peaks. Create a "Dawn" lighting preset: clear sky, golden sun, no fog
- Cut to the village (WS_Village_Aftermath): fires out, light smoke, burnt houses, villagers returning from the caves
- Zarina: "You came back! We hid in the caves when he came. I left that note so you'd know."
- Karim: "The fields will grow again. Thanks to you."
- Baba Roshan: "The Staff chose well. Rest now, traveler. The valley is free."
- Fade to the title "HORIZON OF HUNZA" → credits

S25_End
- After the credits → back to the main menu, and delete the save

YOUR CHECK:
- Intro cutscene with both lines, and the boss bar says THE JINN
- Phases 2 and 3 trigger at the right health with their lines and changes
- Dying retries from the fight start without the intro
- The epilogue plays fully → credits → main menu, with Continue disabled

=====================================================
## PHASE 10: FULL PLAYTHROUGH & POLISH
- Play from New Game to the credits and fix every blocker: broken transitions, NPCs out of order, missing objectives or markers, collision problems, softlocks, sequence breaks, wrong checkpoints
- Test Continue from every checkpoint (CP01–CP11): correct position, step, inventory, staff, lighting and world state
- Difficulty: the blizzard, ambush, puzzle and boss are challenging but fair, with no unavoidable deaths
- Pacing: report the real time of each phase. Total target ~40 min
- Audio: ambience per area plus combat and boss music if available
- The HUD is hidden in cutscenes and dialogue, captions never overlap, and every hint is readable
- Hide debug features from normal play (Debug Start Step stays editor-only)
- Check FPS in the heaviest scenes: blizzard, burning village, boss
- Final report: what works, what you fixed, time per phase, and anything you couldn't verify

=====================================================
## PHASE REPORT FORMAT (after EVERY phase, keep it SHORT)
1. Done: what you built or changed (bullets)
2. Assets: new or changed asset names, and where things are placed
3. How to test: which Debug Start Step to use
4. Checklist: the phase's YOUR CHECK list with PASS/FAIL
5. Manual steps: anything I must do by hand (only if needed)
Then STOP and wait for my command.

START NOW: read Docs/HoH_EnvironmentMap.md, save this plan to Docs/HoH_StoryPlan.md (if you can), then do PHASE 1 ONLY.
