# SWARAJYA 3D – Full Campaign Design v1.0

## Project goal
A complete start-to-finish historical action-adventure about Chhatrapati Shivaji Maharaj, structured as 20 chapters with a connected world, explorable forts, cavalry, naval missions, stealth and *Ganimi Kava*. This is an original game design inspired by the historical subject, not a verbatim adaptation of Babasaheb Purandare's copyrighted two-volume book.

## Campaign architecture
- **Prologue:** cinematic opening at Shivneri; movement, camera, interaction and horse tutorials.
- **Act I – Foundations:** Chapters 1–5; Shivneri, Pune, Torna, Rajgad, Javळी.
- **Act II – Survival and strategy:** Chapters 6–13; Pratapgad, Panhala, Pavan Khind, Konkan, Lal Mahal, Surat, Purandar, Agra.
- **Act III – Sovereignty:** Chapters 14–18; fort recovery, Sinhagad, Rajyabhishek, navy and southern expedition.
- **Act IV – Legacy:** Chapters 19–20; administration, final period and historical epilogue.

## Core gameplay systems
1. **Third-person controller:** walk, run, crouch, climb, jump, interact; camera collision and touch controls.
2. **Combat:** lock-on, light/heavy attacks, block, parry, stamina, weapon switching, hit detection and enemy telegraphs.
3. **Horse system:** mount/dismount, walk/trot/gallop, stamina, follow roads, mounted travel and mounted combat.
4. **Ganimi Kava:** scout patrol routes, mark guards, choose entry points, use terrain/cover, coordinate distraction, strike-and-withdraw, alarm level and escape.
5. **Fort simulation:** exterior approach, gates, walls, bastions, inner court, water cisterns, storehouses, palace/administrative zones, vertical traversal and multiple routes.
6. **Squad command:** recruit/assign Mavlas, follow/hold/stealth/attack/defend orders, morale and supply.
7. **World simulation:** day/night, weather, fog, regional ambience, wildlife, village NPC schedules and dynamic patrols.
8. **Naval gameplay:** ship steering, wind/current abstraction, coastal patrol, boarding and fort resupply.
9. **Progression:** chapter unlocks, skills, equipment, fort hubs, companion roster and optional historical side quests.
10. **History codex:** dated timeline, people, places, maps, source notes and confidence labels (well-attested / debated / traditional account / fictional gameplay).

## Historical integrity rules
- Separate documented events from oral tradition and fictional connective scenes.
- Avoid presenting invented dialogue as quotations.
- Where dates or details differ among sources, show a short “Historical note” in the codex.
- The book is a reference/inspiration only; do not reproduce its prose, chapter text, or distinctive dialogue.
- Have a Marathi history reviewer check mission scripts, names, costumes, fort layouts and chronology before release.

## Technical production order
### Milestone 1 – Stable playable foundation
- Preserve existing menu and chapter selection.
- Fix renderer boot and fallback; add a loading timeout and clear error reporting.
- Use one input state model for touch and keyboard.
- Add camera collision and player visibility checks.

### Milestone 2 – Vertical slice (Chapter 1)
- Shivneri exterior + courtyard + gate + ramparts.
- One hero model, one horse, 3 enemy archetypes, 2 friendly Mavlas.
- Explore, interact, mount, stealth, combat, checkpoint and mission completion.
- Target Android Chrome first; profile on mid-range phones.

### Milestone 3 – Reusable systems
- Modular fort kit, terrain kit, character rigs, animation state machine, horse controller, AI patrol/alert, mission scripting and save system.

### Milestone 4 – Campaign production
- Build the 20 missions using reusable systems and region-specific assets.
- Create cinematic sequences and Marathi voice-over.
- Add historical codex and optional side missions.

### Milestone 5 – QA and release
- Test Android performance, touch targets, memory, loading, save/resume, accessibility and browser compatibility.
- Only after stable web build, package Android APK/AAB with a proper native wrapper and device testing.

## Asset requirements
- Hero: high-quality rigged humanoid, facial blendshapes optional, layered costume, turban, jewellery, sword and shield.
- Horse: rigged quadruped, walk/trot/gallop/turn/rear animations, saddle and tack.
- NPCs: Mavla infantry, cavalry, scouts, guards, officers, villagers, courtiers, sailors.
- Environment: modular basalt fort walls, gates, bastions, stairs, cisterns, palace, village, forests, ghats, coastal cliffs, ships and interiors.
- Weapons/props: talwar, dhal, bhala, bow, arrows, matchlock, cannon, standards, supplies and period-appropriate tools.

## Important scope note
A full 20-chapter open-world game is a substantial production, not a single HTML patch. The current V6 prototype is a technical starting point. This document is the campaign specification and production plan; it is not a claim that all 20 chapters or final 3D assets are already implemented.
