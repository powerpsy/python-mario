# Kirby Project Roadmap

This roadmap lists prioritized goals and tasks to turn the prototype into a full Kirby-like game. Each task has a stable ID so we can track progress across edits and PRs.

Numbering scheme
- Major.Minor: Major is a high-level area (1 = MVP mechanics, 2 = Architecture & assets, 3 = Content/Levels, 4 = Enemies & AI, 5 = Kirby mechanics, 6 = Polishing, 7 = Input, 8 = Tests & optimization, 9 = Packaging).
- Minor increments for concrete, implementable steps.
- Status: TODO / IN-PROGRESS / DONE

How to use
- Edit the `roadmap.json` file to change a task `status` (or use `scripts/update_roadmap.py` to mark tasks done / see the next task).
- When implementing a task, set status to `IN-PROGRESS`. When complete, set to `DONE`.
- The script `scripts/update_roadmap.py` provides `show`, `next`, and `mark <ID>` helpers.

Current roadmap

## 1. MVP mechanics
- 1.1 Movement, jump, collisions — TODO
- 1.2 Inhale mechanic (aspirer ennemis/objets) — TODO
- 1.3 Attack / copy ability base — TODO
- 1.4 Camera & tilemap demo level — TODO

## 2. Architecture & assets
- 2.1 Split code into modules (`main.py`, `player.py`, `world.py`, `entities.py`, `assets.py`) — TODO
- 2.2 Add `assets/` skeleton and placeholder sprites — TODO
- 2.3 Add `requirements.txt` and `README.md` — TODO

## 3. Content & levels
- 3.1 Add TMX level loader (Tiled) or JSON tilemap loader — TODO
- 3.2 Create tilesets and collision layers — TODO
- 3.3 Build 2 sample levels — TODO

## 4. Enemies & AI
- 4.1 Enemy base class and patrolling enemy — TODO
- 4.2 Hurt & death handling, drop items — TODO
- 4.3 Spawn points and simple waves — TODO

## 5. Kirby-specific mechanics
- 5.1 Inhale suction + swallow logic (pickup) — TODO
- 5.2 Copy powers framework (switchable states) — TODO
- 5.3 Specific copy abilities (e.g., Sword, Fire) — TODO

## 6. Polishing & UI
- 6.1 HUD (lives, power, score) — TODO
- 6.2 Particles, VFX, SFX — TODO
- 6.3 Menus, pause, transitions — TODO

## 7. Input & controller
- 7.1 Gamepad support & remapping UI — TODO
- 7.2 Input test harness — TODO

## 8. Tests & optimization
- 8.1 Basic smoke/unit tests for physics helpers — TODO
- 8.2 Profiling and performance budget (particles, draw calls) — TODO

## 9. Packaging & release
- 9.1 PyInstaller build spec & include assets — TODO
- 9.2 Release notes and usage README — TODO


Tracking convention example
- In `roadmap.json` each task has `id`, `title`, `status`, `priority`, and `estimate_hours`.
- Use `scripts/update_roadmap.py next` to print the next TODO according to priority and ID.


