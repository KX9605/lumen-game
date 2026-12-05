# LUMEN WORKLOG (read this first when resuming)

Owner: Krish. Current published version: v0.9.7 (https://claude.ai/artifact/1f1hwBHQXDgkUSYZJUz9c9). Source copy: lumen_v0.9.7_source.html. Checks: 49 (add #test to the link, or `node run_tests.js`).

## How to resume after a quota reset
1. Open the game file (or the attached copy). Read the status header at the top (RESUME PROTOCOL and QUEUE).
2. Run the checks. All must pass before and after every change.
3. Take the first QUEUE item. Edit ONE module with small old_str/new_str edits (Artifact tool, action "edit", with the url). Never rewrite the file. New features are new sealed modules that talk through the Bus.
4. After publishing, run the checks on the published file. Update the status header and this worklog.
5. Tell the owner: what was done, what is next, anything that needs a decision. Ask only when truly blocked; if the owner writes "continue", decide and keep working.

## Iteration log
- v0.8.1: CONFIG sealed (frozen). 30 checks.
- v0.9.0: Midnight deep purple look; neon retired (saves migrate); Home v1; Levels grid; back arrow in game; version number from CONFIG. 36 checks.
- v0.9.7: turn-upright hint moves to the side in landscape (no longer covers the level title). 49 checks.
- v0.9.6: polish after real-browser screenshots (opaque page backgrounds, shared Levels width, more room under the top bar, larger Home preview on big screens). 49 checks.
- v0.9.5: layout for every device: Home preview overlap fixed, bottom bar moved out of the scrolling page, centered column on tablets and desktops, pure fit() with a 12-device test, upright hint, hover and keyboard shortcuts. 49 checks.
- v0.9.4: level difficulty plan (CFG.plan; sizes 6x8 to 7x9, branching 0.45 to 0.10, breather every fifth level; solver data regenerated for 80 levels). 46 checks.
- v0.9.3: Settings switches and the PREFS module (music, effects, vibration, reduce motion). 44 checks.
- v0.9.2: in-game restyle for Midnight (coin pill opens shop, status row, violet board, theme-driven colors, coins on the win card, hint line on levels 1 to 3). 40 checks.
- v0.9.1: living Home (real Continue board with an honest, non-spoiler light wave); progress dots; first-run welcome; Zen, Daily, Free coins row; resume queue in the header. 39 checks.

## Decisions the assistant made on the owner's behalf (owner away; change any of them)
1. Continue opens the first unfinished unlocked level (SAVE.lvl). Reason: matches what players expect and keeps Home and Levels consistent.
2. Home shows the real next board, not a decorative picture. Reason: honest preview; and it demonstrates the mechanic.
3. Daylight (pastel) look dropped; Black and White kept as a 300-coin unlock (placeholder price).
4. No avatar on Home (there is no profile). Add one only with login.
5. Zen, Daily, Free coins moved into one bottom row. Reason: no overlap with the board on narrow phones, equal touch targets.
6. Daily shows "Soon" and only toasts "coming soon". It is not pretending to work.
7. Sora stays as the font.

## How to see the game (use this before and after any visual change)
Run `python3 screenshots.py lumen_v0.9.7_source.html` (needs Python Playwright with Chromium, available in the work session). It saves phone, iPad portrait or landscape, laptop and landscape-phone screenshots of Home, Levels and a game level to /tmp as PNG and prints page errors. Open the PNGs with the image viewer tool. It is a local render, not the claude.ai viewer, and the web font does not load there.

## Known issues
- Phone turned sideways with a big board shows the "turn upright" hint; a true landscape layout for phones is not built.
- In-game restyle is built but not seen on a phone (board colors, top bar height on short screens).
- The difficulty curve is a proxy (branching, size, taps), not validated with real players; Intermediate to Advanced is a mild step.
- Hint on level 51 can cost extra taps (the stored best solution is cheaper than the generator solution).
- Rewarded ad is a 3 second placeholder; must be replaced before release (Q8).
- Nothing has been tested on a real phone. Home height on very short screens (under 600 px tall) is unverified.
- No migration code for saves yet (save has a version field v:1).

## QUEUE (also in the game header)
Q4 Frozen level roadmap (Batch 4): sets, tags (tease, easy win, breather), pacing wave, per-level seed and minimum.
Q5 Tutorial levels 1 to 4 (hand designed; keep the word Perfect).
Q6 Daily puzzle, then Challenge mode.
Q7 Hardening: phone checklist, performance, corrupt-save tests, set CFG.dev to false.
Q8 Store packaging: wrapper, real rewarded ads, privacy policy, listing, Google Play closed test (12 testers for 14 days; recheck current rules).

## Questions waiting for the owner (not blocking)
- Real phone check of Home and Levels (does it look right, does anything overlap or feel cramped?).
- Final shop prices and the Black and White price.
- Your definition of "hard" (current proxy: more branching tiles, larger boards, more taps; tune CFG.plan after you play levels 21 to 80).

## Where I stopped (read this to continue)
Last published: v0.9.7, all 49 checks pass, checked in a local Chromium at phone (412x915), iPad (820x1180 and 1180x820), laptop (1920x1080) and phone sideways (844x390). Not yet seen: Shop, Settings, Zen setup, the win card, and Home with progress (stars and dots filled). NEXT ACTIONS in order: (1) run screenshots.py and view Shop, Settings, Zen and the win card at phone and laptop size (add them to the script), fix anything cramped; (2) queue Q4 (frozen level roadmap, tags); (3) Q5 tutorial; (4) Q6 daily puzzle; (5) Q7 real-device checks by the owner; (6) Q8 store packaging.
