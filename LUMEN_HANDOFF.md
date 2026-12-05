# LUMEN: Complete Handoff for the Next AI

Version described: **Lumen v0.9.7**. Sections 14 to 20 (at the end) list what changed after v0.7.0 and OVERRIDE older sections where they differ. Owner: **Krish**. Written so a new AI can continue the project without asking basic questions.

Read sections 1 to 3 first. Section 11 lists what is decided and what is still open.

---

## 1. What Lumen is

A calm, glowing mobile logic puzzle. A board of pipe tiles has one glowing **source**. The player **taps a tile to rotate it 90 degrees clockwise** to carry light from the source to **every tile**. All tiles lit = level won. Light flows as a color-shifting wave, bulbs glow gold, and a musical chime plays as tiles connect.

- Style: dark neon (cyan to violet), "satisfying", cozy. Target feeling: curiosity, then competence, flow, release (the all-lit wave), a near-miss tension, and a pull to improve stars.
- Reference feel: pipe-rotation puzzles and Colorline (connect-the-dots). Do not copy any existing game's name, art or layout.
- Form: one self-contained HTML file (about 42 KB), published as a claude.ai artifact (private until the owner shares). Source copy is delivered next to this file: `lumen_v0.9.7_source.html`.
- Artifact link: https://claude.ai/artifact/1f1hwBHQXDgkUSYZJUz9c9 (the owner may have to share it; if you cannot open it, use the attached source file).
- Master plan document (design, launch, monetization): https://claude.ai/artifact/1aeCtyAja9aMvDjLvstf5i ("Lumen: Game Logic, Build Plan and Launch Plan").
- Never been tested on a real phone by the assistant (it cannot). Logic is tested automatically; looks and touch feel are unverified.

## 2. Working rules the owner set (follow these)

1. **Do not change code until the owner says "go"** (or equivalent). Discuss first when asked to decide things together, with pros and cons.
2. **Isolation is mandatory.** Every part is its own sealed module. Edit only the module you are told to. Never rewrite the whole file to fix one thing. Every new feature ships as its own sealed module that talks to the rest only through the event Bus. (This is also written at the top of the game file.)
3. **Work must be resumable after the assistant free quota resets.** The published file is the source of truth. Make small targeted edits. Keep the status header at the top of the file current (version, done, next, known bugs).
4. **Honesty about verification.** Say plainly what was tested and what was not. The owner has repeatedly asked to know the difference. Never present a guess as a fact.
5. **Explain simply and teach the technical side** alongside (the owner wants both).
6. **Named sounds are permanent.** "sound 1 of tile turning" (SFX.turn1), "sound 1 of tiles connecting" (SFX.connect1), "sound 1 of all tiles connected" (SFX.allConnected1). The owner loves the last two; the turn sound is "not 100%" but must stay available. Never edit a sound 1. New versions become sound 2, sound 3 and the call is switched.
7. **Keep the word "Perfect"** on the win card for 3 stars (and especially for tutorial levels). **Do not build tutorial levels yet** (owner postponed them).
8. **The owner is a developer: nothing may be locked for him.** A developer panel exists (section 8). Before release, set `CFG.dev=false`.
9. Ask at most one question at a time; state assumptions otherwise.

## 3. How to work on the file (practical)

- The file starts with a **status header comment** and a **module contract list**. Read it first.
- Modules appear in this order: CONFIG, STORE, GENERATOR, AUDIO, BUS, GAME, FX, RENDER, UI, LEVELDATA, SCORING, ALLOWANCE, HINTS, NEARMISS, DEVTOOLS, SCREENS, WIRING, TESTS, MAIN. Each begins with a comment `/* ===== MODULE: NAME ... ===== */`.
- **To change something:** make a small old_str/new_str edit inside one module. With the Artifact tool use action "edit" (url plus edits). Each old_str must match exactly once. If your new text contains an old_str, apply the edits in an order that avoids duplicate matches (this has caused one failed batch).
- **Important lesson:** if you change the file in the container with a script and then use the Artifact "edit" action, the tool may rebase on the published copy and drop your container change (this once dropped the LEVELDATA module and would have broken winning). Prefer one route: either all edits through the Artifact edit action, or edit the container file and publish it with `url`. After publishing, re-run the tests on the file that was actually published.
- **Run the tests after every change.** In a browser: open the game link with `#test` at the end (a results panel appears; tap to close). Headless: the `run_tests.js` harness (loads the page script in Node with a stubbed browser, `hash:'#test'`). All checks must show PASS (49 at v0.9.6).
- Visible text uses typographic apostrophes and quotes; code uses straight ones.

## 4. Game rules and logic (exact)

**Board and tiles.** A board is C columns by R rows. A tile is a 4-bit mask of arms: bit0 North, bit1 East, bit2 South, bit3 West. Rotating clockwise by k steps moves arm d to (d+k) mod 4: `mrot(m,k)=((m<<(k&3))|(m>>(4-(k&3))))&15`. A tile stores its **solved mask** `m` and a counter `turns` (number of clockwise taps from solved); its current mask is `mrot(m,turns)`.

**Tile types by rotation period `per`:** cross (4 arms) per=1, not tappable and costs nothing; straight (masks 5 or 10) per=2; corners, tees and ends per=4. **Source** (`src`): exactly one tile, always glowing, can be rotated. **Bulb** (`bulb`): a one-arm tile that is not the source.

**Light propagation.** Breadth-first search from the source. Light passes between neighbors only if both tiles have arms facing each other. Each lit tile records `dist` (steps from the source) and `from` (arm toward its parent). `dist` drives color shift (hue = 185 + min(dist,24)*6) and the stagger of the glow wave; `from` drives flow animation direction.

**Win condition:** every tile is lit. (Any arrangement that lights everything wins, not only the generated one. Arms may point at walls or unmatched neighbors.)

**Tapping.** Tap rotates one tile clockwise, `moves` increases by 1, light is recomputed. Taps are ignored while a tile is still in its entrance animation (the Render module answers `hit()` with -1) and after the level is won. Cross tiles are ignored without cost.

**Generator (deterministic, solvable by construction).** `gen(level)` uses a seeded RNG (mulberry32; seed = level*7919 + attempt*104729 + 13). It grows a spanning tree over the whole board: keep an active list; with probability p = 0.62 - 0.05*tier take the newest cell (long snaking paths) else a random active cell; attach it to a random unvisited neighbor; a cell may have at most 3 connections (fallback attempts 100 and 101 allow 4); if the tree does not cover all cells, retry with the next attempt number. The **source** is a random cell with at least 2 connections. Each tile gets a random scramble `s` in 0..3. The unscrambled tree is a valid solution, so every level is solvable. At load, if a scramble is already a win, tiles are turned until it is not. `par` = sum over tiles of `(per - turns%per)%per` (taps to undo the scramble).

**Board sizes by level** (`CFG.tiers`, `CFG.perTier=4`): levels 1-4 are 3x4, 5-8 are 4x5, 9-12 are 5x6, 13-16 are 6x7, 17-20 are 6x8, level 21 and up are 7x9. (So levels 21 to 80 share one board size; difficulty differences among them are small. This is a known weakness.)

**Scoring** (`Scoring.rate(level, taps, par)` returns `{stars, score, min, exact}`). `m` = true minimum taps for the level (from LEVELDATA for levels 1-80; otherwise falls back to `par`, which was equal to the true minimum in 79 of 80 checked levels). Score = min(100, round(100*m/taps)). Stars by set:

| Levels | 3 stars | 2 stars | otherwise |
|---|---|---|---|
| 1-20 (Beginner) | taps <= m+2 | taps <= 1.6m+2 | 1 star |
| 21-40 (Intermediate) | taps <= m+1 | taps <= 1.5m+1 | 1 star |
| 41-60 (Advanced) | taps <= m+1 | taps <= 1.5m | 1 star |
| 61+ (Expert) | taps = m | taps <= 1.4m | 1 star |

The win card shows stars, "N moves, score S", and the title "Perfect" at 3 stars, otherwise "All lit". The par is no longer shown on screen. Tolerances are a proposal to tune after playtests.

**Undo.** Reverses the last tap (turns-1, moves-1), only while playing, using a history stack cleared at level load. Costs one free undo.

**Hint.** `Hints.pick()` returns a tile whose `turns` is not a multiple of its period (it differs from the generator solution), preferring tiles adjacent to a lit tile. The UI shows a pulsing gold frame around it for 5 seconds. Following hints always leads to a win (tested). On level 69 the true optimum is 2 taps cheaper than the generator solution, so a hint can cost up to 2 extra taps there.

**Free allowance.** 3 hints and 5 undos per day, refilled when the phone local date changes (`Allowance`). Stored on the device only.

**Near-miss help.** If exactly one tile is unlit for 8 seconds, a toast says "One tile left. Look again near the light."; at 25 seconds it says the hint button will point the way.

**Save data** (localStorage key `lumen.v1`): `{v:1, lvl, stars:{level:stars}, mute, day, hints, undos}`. `sanitize()` repairs corrupt data. There is a version field but no migration code yet; add migration before changing the shape.

## 5. Architecture

Single file, modules as closures with frozen public APIs; modules talk through an event **Bus**. Only WIRING connects modules. The contract list at the top of the file is authoritative; summary:

| Module | Owns | Exposes | Notes |
|---|---|---|---|
| CONFIG | tuning numbers `CFG` (tiers, perTier, pad, key, dev) | CFG | read-only for everyone |
| STORE | saved progress | SAVE, save(), sanitize() | only module touching localStorage |
| GENERATOR | level building | gen(), rng(), deg(), mrot() | pure: no screen, no state |
| AUDIO | sound, vibration | audio(), tone(), note(), SFX.*, buzz() | SFX has turn1, blocked1, connect1, allConnected1, toggle1, undo1, hint1 |
| BUS | event hub | on(), emit() | |
| GAME | board state `G` and rules | G (others read only), load(), tap(), undo() | announces on the Bus; never calls sound, effects, screen or saving |
| FX | particle list | burst(), update(), draw(ctx) | |
| RENDER | canvas and tile animation fields (ang, av, pop, glow, hue, delay, in, vl) | canvas, layout, draw, update, hit, pos | never writes rule fields |
| UI | buttons, HUD, win card, toast | UI.hud(), UI.win(), UI.toast(), start() | has no private state; not wrapped |
| LEVELDATA | data only: true minimums and best solutions for levels 1-80 | LEVELDATA | made offline, see section 6 |
| SCORING | stars and score | rate() | pure |
| ALLOWANCE | SAVE.day, SAVE.hints, SAVE.undos | left(), use(), refill(), FREE | |
| HINTS | nothing | pick() | pure read of G |
| NEARMISS | a timer | update(dt) | only emits events |
| DEVTOOLS | developer panel | html(), preview() | turn off with CFG.dev=false |
| SCREENS | menu pages | show(), hide() | home, levels, themes, premium, settings, dev |
| WIRING | nothing | none | the only connector of modules |
| TESTS | none | runTests(), showTests() | run with `#test` |
| MAIN | frame loop | none | update, FX update, NearMiss update, draw |

**Bus events:** `tapped(i, blocked)`, `gained(litCount)`, `changed`, `won({lvl,moves,par,spots})` (GAME); `hint(i)`, `nearmiss`, `needhint`; `play(level)`, `home`, `togglesound`, `undoreq`, `hintreq`, `devact(name)` (menus and buttons).

**Rendering.** One full-screen canvas. Each tile: rounded glass background, dim steel pipe, additive glowing layers when lit, animated dash flow along lit arms (direction follows the light), gold bulbs, a pulsing source with an expanding ring. Rotation uses a damped spring (slight overshoot). Tiles appear with a staggered pop-in. Win: particle bursts at bulbs and source plus a flash. The orbs that used to float in the background were removed on request.

**Screens.** HUD top left "Level N", top right moves and "x of y lit". Bottom bar: Home, Undo (badge), Hint (badge), Restart, Sound. Home screen: logo, Play or Continue, four mode cards (Daily puzzle, Zen, Practice, Training, all placeholders marked "soon"), links to Levels, Themes, Settings, Premium. Levels page: four sets (Beginner 1-20, Intermediate 21-40, Advanced 41-60, Expert 61-80), locked until reached, stars shown. Themes page: the 8 themes listed, only Neon Laser active. Premium page: placeholder list. Settings: sound toggle, how to play, developer tools row, version string (typed by hand in SCREENS; update each release).

## 6. Solver and level data

- **Why:** the owner wanted the true minimum taps per level for fair stars. The scramble count (`par`) is only an upper bound.
- **Method (offline):** Google OR-Tools CP-SAT. One boolean per tile orientation; an arm exists if the chosen orientation has it; a link exists only if both facing arms exist; a flow model forces every tile to be reachable from the source over links (source sends n-1 units, each other tile consumes 1); minimize total taps. Cross tiles are fixed at cost 0.
- **Validation:** matched a brute-force search on all four 3x4 levels (1 to 4); for all 80 levels the solution was verified to light every tile and the cost to equal the optimum. An in-game test plays each stored solution through the real rules and requires a win in exactly the stored minimum.
- **Findings:** minimum equals par on 79 of 80 levels (level 69 is 2 lower). Levels 1-4 need 15 to 23 taps (not 1 to 3), so the planned tutorial levels will have to be hand-designed.
- **Data format** (`LEVELDATA = {gen:1, min:[...80 numbers], sol:[...80 hex strings]}`): `sol[l-1]` packs the target orientation `k` (0..3, clockwise turns from solved) of each tile, two tiles per hex digit: digit = k(2j)*4 + k(2j+1). Decode tile i: `d=parseInt(sol[i>>1],16); k=(i&1)?d&3:d>>2`. Taps needed for a tile = `(k - turns) mod 4`.
- **If the generator changes, LEVELDATA must be regenerated** (the in-game test will fail otherwise). Steps: run `dump.js` (loads the real game script with a stubbed browser and writes `/tmp/levels.json`), then `solve.py START END` (needs `pip install ortools`), then rebuild the two arrays and replace the LEVELDATA block. Both scripts are in this folder. Levels 1 to 80 took under a minute in total on one core.

## 7. Tests (24 checks, all pass at v0.7.0)

Generator: 300 levels structurally valid and solved layout lights every tile; same level gives same board; rotation math; save sanitizing; loaded levels never start solved. Sound registry exists. Rendering never changes rule state (120 frames). One tap changes exactly one tile and announces once. Invalid taps ignored. Entrance-animation input blocked. Menus never change the board. Effects run without errors. Stored solutions win in exactly the minimum on 80 levels. Scoring is monotone, 100 at the minimum, 50 at double. Hints always lead to a win. Undo works and nothing-to-undo does nothing. Allowance refills and decrements. Near-miss is quiet normally and speaks at 8 and 25 seconds with one tile left. Developer panel renders and view mode toggles without saving; reset needs two taps. Win handling is skipped in `#test` mode so tests never touch real saves.

## 8. Developer panel (CFG.dev)

Home, Settings, Developer tools. View toggle between **My progress** and **Completed game** (all levels open, wins not saved). Play any level number, set my level, give 3 stars below a number, refill hints and undos, reset all progress (two taps). Shows board size and best taps for the current level. Set `CFG.dev=false` before release.

## 9. Build status

**Done:** core loop; generator; true-minimum solver data for levels 1-80; scoring; named sounds; undo, hint, lit counter, near-miss message; free daily allowance; home, levels, themes, premium, settings screens (UI only); developer panel; self-tests; module isolation (STORE, GENERATOR, AUDIO, GAME, RENDER, FX, SCREENS, SCORING, LEVELDATA, ALLOWANCE, HINTS, NEARMISS, DEVTOOLS, BUS).

**Not built:** tutorial levels (postponed by owner); frozen level roadmap with difficulty-picked levels and tags (tease, easy win, breather) (Batch 4, needs a difficulty definition from the owner); coins, shop, rewarded ads, purchases; daily puzzle; Zen mode; Challenge mode; themes other than Neon Laser; login and cloud sync; store packaging; analytics; share card; migration code for saves; levels beyond 80 have no stored minimum.

## 10. Known limitations and unverified items

- Not tested on a physical phone. The bottom bar has five buttons (reduced to 50 px, 10 px gap) and may be tight on very narrow screens.
- Menu pages never checked visually.
- Levels 21 to 80 all use 7x9 boards, so difficulty rises little; sets differ mostly by label.
- The Settings version string is typed by hand.
- Hint and allowance data live on the device and can be edited by a determined player (acceptable for a casual game).
- Real-money purchases and ads need a store-app wrapper; the current build is a web page.
- Store costs and rules quoted below were checked in October 2026 and must be rechecked before acting.

## 11. Product decisions: status and trade-offs

Status key: **Direction** = owner stated it as the plan but asked to finalize together with pros and cons; **Open** = not decided.

| # | Topic | Status |
|---|---|---|
| D1 | Rewarded ads only, no random screen ads | Direction (owner: "unless there is not much potential") |
| D2 | Coins: earned by ads (and play), spent on themes, hints, undos | Direction |
| D3 | Zen mode with unlimited hints and undos and selectable grid size | Direction |
| D4 | Remove Practice and Training modes | Direction |
| D5 | What is free and what is premium; whether premium exists | Open |
| D6 | Login and cloud sync | Open (recommended: none at launch, add an export/import save code, add sign-in later) |
| D7 | Star tolerances, daily-puzzle date, hint effect on stars | Open (current values are proposals) |

### D1 Rewarded ads only
- Pros: matches a cozy product; players trust it; better reviews; the player chooses; ads become a way to earn coins.
- Cons: earns less per player than full-screen ads; needs a store app plus an ad SDK; "remove ads" loses its value as a premium feature.
- Suggested rule: launch with zero forced ads. Revisit only if, after a soft launch, retention is healthy (published 2026 benchmark: median about 22% next-day return) but revenue per daily player cannot cover costs. If revisited, cap to one skippable-by-design full-screen ad after every several wins, never in the tutorial or during a near-miss.

### D2 Coins and the shop
- Pros: gives rewarded ads a purpose; themes become goals; hint and undo packs let players buy relief without a subscription.
- Cons: balance is hard (too generous means no spending, too stingy means frustration); selling hints can feel like selling the puzzle's answer.
- Illustrative starting numbers (NOT decided, for tuning): win 10 coins, 3-star bonus +10, daily puzzle +50, one rewarded ad +30 (cap 5 per day), hint 30, undo 10, theme 600 to 1500.
- Open sub-question: should using a hint reduce stars? Suggested: no penalty in campaign; forbidden in a future Challenge mode.

### D3 Zen mode (unlimited hints and undos, selectable grid size)
- Pros: strong fit for wind-down players; no pressure; safe place to learn; differentiator.
- Cons: needs the generator to accept an explicit size (today size is tied to level number); unlimited hints make boards trivial (fine for relaxing); possible farming if Zen paid coins or stars (so Zen should give none).
- Option: free Zen in small sizes, larger sizes premium (see D5).

### D4 Remove Practice and Training
- Pros: smaller scope; fewer modules and tests; avoids duplicating Zen (unlimited hints teach) and the tutorial.
- Cons: loses a skill-improvement hook and a possible premium feature.
- Suggested: remove for v1; later they can return as one "skill boards" engine. Current placeholders to delete: Home mode cards and the Premium list entry.

### D5 Free versus premium
Because there are no forced ads, "no ads" is almost worthless as a premium benefit. Options:
- **A. No premium at launch.** Coins (earned or bought) and theme packs only. Pros: simplest, fewest store rules. Cons: no recurring revenue.
- **B. One-time "Lumen Plus" purchase.** All themes, bigger daily hints/undos, all Zen sizes, cloud sync when it exists, supporter badge. Pros: casual players prefer one-off prices. Cons: small audience, needs restore-purchase handling.
- **C. Subscription.** Same benefits, recurring. Pros: recurring income. Cons: low conversion in casual puzzle games, more store rules, can feel pushy.
- Suggested free forever: all campaign levels, the daily puzzle, Zen, 3 free hints and 5 free undos per day, the default theme, coins from rewarded ads. Never lock levels or the core game. Suggested path: launch with A, add B after retention data.

### Summary of known facts used for these decisions (recheck before acting)
Apple Developer Program: $99 per year. Google Play registration: $25 once. Both stores take 30% normally and 15% under a small-business program for developers under $1 million per year. New personal Google Play accounts must run a closed test with at least 12 opted-in testers for 14 days before production. Firebase free plan covers sign-in for up to 50,000 monthly users with no card. itch.io hosts HTML5 games free. Published figures for casual ad-only games: roughly $0.01 to $0.05 revenue per player per day (varies widely); 2026 median retention about 22% (day 1), under 4% (day 7), under 1% (day 30). Nothing here is a profit guarantee.

## 12. Marketing and distribution plan (zero budget)

1. Make assets: 5 to 10 short clips of the light wave (the win moment is the advertisement), a one-line pitch, a name check for conflicts.
2. Free web beta on itch.io plus the shared link; collect feedback with a free form; aim for about 100 players and watch tutorial completion, level 10 reached, next-day return.
3. Quality gate: do not promote the store version if next-day return is below about 22%.
4. Google Play closed test: recruit 20 to 25 testers (losing one below 12 resets the 14-day clock). Pay the $25 only at this point.
5. Launch Android first; add iOS when revenue covers $99 per year. Short videos (TikTok, Reels, Shorts), puzzle and cozy-game communities, a spoiler-free share card, store keywords.
6. After launch: about 3 clips a week, answer reviews, ask for a rating once after a happy win, release themes as events, pay for installs only when each install earns back more than it costs.
No result is promised; short-video reach is unpredictable.

## 13. Recommended next steps (in order)

1. Settle D1 to D7 with the owner (one at a time, with pros and cons).
2. Remove Practice and Training placeholders if D4 is confirmed.
3. Batch 4: frozen roadmap. Needs the owner definition of "hard"; then generate many candidate seeds per board size, measure (true minimum, branching tiles, misleading tiles), pick levels into the pacing wave (easy, medium, medium, hard, breather), tag tease and easy-win levels (the owner liked the "one tile won't connect" feeling and wants an easy level after it), and freeze seeds, tags and minimums as data. Add generator support for explicit size (needed by Zen).
4. Tutorial levels (hand-designed; levels 1 to 4 currently need 15 to 23 taps; keep "Perfect").
5. Coins, shop, rewarded-ad hooks as separate sealed modules; daily puzzle; Zen; Challenge.
6. Hardening on real phones (the owner will report), then store wrapper, ads, purchases, privacy policy, consent, store listing, closed test, launch.

---

## 14. Changes in v0.8.0 (overrides earlier sections)

**Owner directions carried out:** Zen mode, coins, shop, rewarded-ad earning (placeholder), black and white theme, a new home screen, ambient sound. Practice, Training, the Premium page and the Levels page were removed (the home map replaces Levels). No premium tier at launch (my earlier recommendation, option A in D5); to revisit later.

**New and changed modules** (all sealed, talking through the Bus; see the contract list in the file header):
- WALLET: coins (owns SAVE.coins). Earned: 10, 15 or 20 coins per win for 1, 2 or 3 stars (CFG.econ.win), plus rewarded ads. Zen and Completed-game view give no coins.
- THEME: palettes. `neon` (default) and `bw` (Black and White, 300 coins). Add a theme by adding one entry; RENDER and FX read `Theme.get().sat` (0 = no color) and `bg`.
- ADS: **placeholder only.** A 3-second countdown overlay stands in for a real rewarded ad; 30 coins per ad, 5 per day (CFG.econ.ad, adCap). Replace the inside of `Ads.watch()` with a real SDK after the store wrapper exists. Do not ship the placeholder.
- SHOP: catalog and buying. Themes by coins; packs: 3 hints (90 coins), 5 undos (50 coins). Prices are illustrative.
- ALLOWANCE: now has `add()`; daily refill tops up to at least 3 hints and 5 undos instead of resetting, so bought packs survive the day change.
- AMBIENT ("sound 1 of ambient"): slow generative pad plus soft bells through WebAudio; starts on the first tap; quieter during play; obeys the Sound toggle (event `soundchanged`).
- HOMEMAP: the home screen's tilted road of 80 levels, drawn on its own canvas with a simple perspective projection (distance fog at the top, glowing white line for the path walked so far, breathing ring on the current level, flowing dashes, drag with inertia, tap a level to play). Path is a snake: long horizontal runs (4 per row), short vertical steps, sharp joins.
- SCREENS: home (map, top-left round buttons for Daily puzzle, Zen, Earn coins; top-right coins; greeting by time of day; "Level N of 80"; bottom bar Home, Shop, Settings), shop, settings, zen setup (columns 3 to 7, rows 4 to 9), developer panel. Daily puzzle is a stub that shows "coming soon".
- GENERATOR: `gen(seed, size)` now accepts an explicit `[columns, rows]` (used by Zen).
- GAME: `load(l, size)`; `G.zen`. UI shows "Zen CxR", an infinity badge on hint and undo, hides the move counter; the win card says "Nicely done" and offers "Another board". Zen skips scoring, saving and coins.
- DEVTOOLS: also "Add 1000 coins".
- Save data gained `coins, theme, owned, adDay, adN` (sanitized; still no migration code).

**Tests:** 30 checks (added: shop, coins, theme, packs, wallet limits, every Zen size 3x4 to 7x9 solvable). All pass in the headless runner. The home map's drawing code was run in a headless stub for runtime errors only; **its look has not been seen on a real screen.**

**Design intent of the home screen (psychology, no dark patterns):** a calm night-sky road; progress is visible behind you (the lit path) and the next step is clearly marked (curiosity and goal-gradient); a "Level N of 80" line; a slow breathing glow (about 5 seconds) to relax; time-of-day greeting for a small ritual; distance fog makes the future feel reachable; soft ambient sound; coin feedback on rewards. Deliberately avoided: streak guilt, fake urgency, flashing badges for features that do not exist yet.

**Still not done:** frozen roadmap and difficulty tags (Batch 4), tutorial levels, daily puzzle, Challenge mode, login and sync, real ads and purchases, more themes, level data beyond 80, phone testing. Remove the Developer tools row with `CFG.dev=false` before release.

---

## 15. Changes in v0.9.0 (overrides earlier sections; design source: LUMEN_DESIGN.md version 3)

The assistant worked autonomously here (owner away), using the owner's recommended answers to the open design decisions.

- **Look:** Midnight (deep purple) is the default theme. Neon Laser is retired; saved themes named "neon" migrate to "midnight" automatically (STORE sanitize). Black and White remains an unlockable theme (300 coins, placeholder). Palette moved to CSS variables (`--bg #1A0B2E`, `--dim #A99CC9`, `--accent #C9B8FF`, `--gold #F5C542`); primary buttons are white pills with dark text; gold is reserved for coins and stars.
- **THEME module:** each theme now has `sat`, `h0` (starting hue of the light), `hs` (hue spread by distance) and `bg` (three gradient stops). Midnight: sat 0.6, h0 255. Black and White: sat 0.
- **Home screen (SCREENS):** greeting, coin pill, Daily and Free coins chips in a left column, a dimmed non-interactive board of the Continue level, a thin progress line for the current set, a white Continue button (opens the saved level `SAVE.lvl`, the first unfinished unlocked level), a Zen button, bottom bar with four tabs: Home, Levels, Shop, Settings. The road map and the HOMEMAP module are removed.
- **PREVIEW module (new):** draws the dimmed board of the Continue level on Home (read only; uses the generator).
- **Levels screen (new grid):** four columns grouped by set (Beginner 1-20, Intermediate 21-40, Advanced 41-60, Expert 61-80), glowing numerals, three star slots (gold earned, outline unearned), padlocks on locked levels with an aria label, "N of 20 completed" per set, scrolls to the current level. Tapping a locked level shows "Finish level N first". Completed-game view (developer panel) unlocks all.
- **In game:** back arrow top left replaces the Home button in the bottom bar (bottom bar now: Undo, Hint, Restart, Sound). Coin pill, restyled win card and board colors for Midnight are NOT yet done.
- **CONFIG:** frozen with Object.freeze; now also holds `version` (Settings reads it, no more hand-typed version).
- **Tests:** 36 checks (new: theme migration, only two themes, Home shows Continue level and no Practice, Levels has 80 numerals with correct locks, every page button has text or aria-label, lit-versus-unlit brightness at least 3 to 1 in every theme).
- **Not done yet / next:** in-game restyle, tutorial levels (postponed by owner), frozen roadmap with measured difficulty (needs the "hard" definition; proposed: more branching tiles and more misleading near-solutions), daily puzzle, real phone testing, store packaging, real rewarded ads, reduce-motion setting, sound toggles split into music and effects.

---

## 16. Changes in v0.9.1: the living Home (assistant decision, owner gave free hand)

**Idea:** the Home screen is the product's best advertisement. The hero is the real board of the level Continue opens, dimmed, with its own light wave running from the source along the tiles that are actually connected right now. It shows the core mechanic every time the app opens, and it is honest: it lights exactly the tiles the game lights at the start of that level (tested on levels 1 to 80), so it never gives away the solution and never lights the whole board. The loop is about (longest path * 0.35 + 4) seconds: wave, hold, fade. With "reduce motion" on at the system level it shows the lit state without animation.

**Layout (top to bottom):** greeting (or "Welcome to Lumen" on first run) and the coin pill; the hero board (square, as large as fits); "Level N" and the set name; 20 progress dots for the current set (white for finished levels, softly breathing for the next); the white Continue button (START on first run); one row of three equal buttons: Zen ("No timer"), Daily ("Soon"), Free coins ("+30"); bottom bar. The fake avatar was removed (there is no profile yet), and the left chip column and Zen pill from the mockup were merged into the bottom row so nothing can overlap the board on narrow phones.

**Modules touched:** PREVIEW (rewritten: `lit(level)` pure, `mount(canvas, level)`, loop guarded by an id counter), SCREENS (home page only), CONFIG (`version` 0.9.1). New tests: the preview lights what the game lights; the wave starts at the source and the board is never fully lit; Home has the dots and the first-run welcome.

**Resume protocol and queue:** see the status header of the game file (RESUME PROTOCOL and QUEUE Q1 to Q8) and LUMEN_WORKLOG.md. The queue is the source of truth for what to do next.

---

## 17. Changes in v0.9.2: in-game restyle for Midnight (queue item Q1, done)

- **Top bar (two rows):** back arrow and "Level N" (or "Zen C by R") on the left, a coin pill on the right that opens the Shop (Bus event `shop`); under it a status row: bulb icon with "x of y lit" on the left, moves counter on the right (hidden in Zen).
- **Colors from the theme:** THEME tokens now include `u` (hue of unlit pipes) and `b` (hue of bulbs and the source). Unlit pipes are dim violet (`hsl(u, 40*sat %, 36%)`), lit light uses `h0`/`hs`, bulbs and source use `b`, the source pulse ring is pale cyan, the board panel is violet glass (`rgba(42,26,68,.55)`). Black and White uses saturation 0 so everything is gray and white.
- **Win card:** shows the coins earned ("+20 coins" in gold) instead of a toast.
- **Hint line:** "Tap a tile to rotate it. Light every tile." now appears only on levels 1 to 3, before the first move.
- **Count badges:** white circles with dark numbers.
- **Tests:** 40 checks. The brightness check now uses the new unlit formula (at least 3 to 1 lit over unlit in every theme); a new check requires every theme to define all light tokens.
- **Static check used before publishing:** every `$("id")` the code looks up exists in the page (except ids created by menu pages: cn, pv, devn).

---

## 18. Changes in v0.9.3: Settings and PREFS (queue item Q2, done)

New sealed module **PREFS** owns four saved switches: `music`, `fx` (sound effects), `haptics` (vibration) and `reduce` (reduce motion). Settings shows four labelled switches (role="switch", aria-checked). Defaults: music, effects, vibration on; reduce motion off. The in-game sound button stays a separate **master mute** (it silences everything regardless of the switches). Reduce motion also follows the phone setting `prefers-reduced-motion`; when it is on, RENDER, FX and PREVIEW read `Prefs.reduce()` and stop the flowing light, the spring on tile rotation, the pop-in, the glow stagger, particles, the win flash and the Home wave, and the body gets class `rm` which disables CSS animation. AUDIO checks `SAVE.fx`, AMBIENT checks `SAVE.music`, `buzz()` checks `SAVE.haptics`. STORE sanitize defaults the four fields.

## 19. Changes in v0.9.4: level difficulty plan (queue item Q3, done as a first version)

**What changed.** Levels 21 to 80 no longer share one 7x9 board. `plan(level)` in GENERATOR decides board size and branching from numbers in `CFG.plan` (frozen): from level 21 the size grows through 6x8, 6x9, 7x8, 7x9 (ordered by area; an earlier order was not monotone and a test caught it); the branching parameter p (chance to continue the newest cell, high = long snaking paths, low = bushy trees with more tees) falls from 0.45 to 0.10; every fifth level (25, 30, 35, ...) is a **breather**: one size smaller (never larger than the level before) and p = 0.62 (long, gentle paths). Levels 1 to 20 are unchanged (their data and tests stay valid). Zen boards use p = 0.52.

**Measured result** (true minimum taps from the solver, tees = branching tiles, bulbs = leaf tiles; averages per set):
| Set | Sizes | Tees | Min taps | Bulbs |
|---|---|---|---|---|
| Beginner 1-20 | 3x4 up to 6x8 | 6.0 | 38.5 | 7.0 |
| Intermediate 21-40 | 6x8, 6x9 | 10.4 | 64.5 | 11.4 |
| Advanced 41-60 | 6x8 to 7x8 | 12.6 | 68.5 | 13.6 |
| Expert 61-80 | 6x9 to 7x9 | 15.1 | 77.3 | 16.1 |
Breathers average 9.5 tees and 62.8 taps against 13.5 and 71.9 for the other levels in 21 to 80.

**Honest limits.** "Hard" here is a proxy (more branching, larger board, more taps). It has NOT been checked with real players; tune `CFG.plan` after playtests (pStart, pEnd, pBreather, sizes, wave length). The step from Intermediate to Advanced is mild in taps. Tease levels (one tile won't connect) and easy-win tags are NOT assigned yet (queue Q4).

**Data.** LEVELDATA was regenerated for all 80 levels (`gen:3`): true minimum and best solution per level (solver optimal on every level; on level 51 the best solution is cheaper than the generator solution, so a hint there can cost extra taps; earlier note about level 69 is obsolete). If the generator or `CFG.plan` changes again, regenerate with `dump.js` and `solve.py` (see section 6) and replace the LEVELDATA block; the in-game test "stored best solution wins each of 80 levels in exactly the stored minimum" fails until you do. New tests check the plan (levels 1 to 20 keep their sizes, 21 to 80 use allowed sizes, area grows, every fifth level is a smaller, gentler breather).

---

## 20. Changes in v0.9.5 and v0.9.6: layout for every device (from the owner's screenshots)

**Bugs found in the screenshots (owner, desktop browser) and fixed**
1. Home: the preview canvas set its own pixel size from its on-screen size, then grew again on every mount, so on a wide screen it ballooned and covered the buttons. Now the canvas is absolutely positioned inside a fixed-size box (`.pvw`, about 86% of the width up to 420 px, 480 px on screens 700 px wide or more, limited by screen height), and it is sized from `getBoundingClientRect()` with the pixel ratio capped at 2. It rebuilds on window resize (150 ms debounce).
2. Levels: the bottom bar used `position: fixed` inside the scrolling page, and that page had `backdrop-filter`, which turns fixed children into scrolling ones. The bar is now its own element `<nav id="nav">` outside the page (SCREENS fills it for Home, Levels, Shop and Settings only; one router `route` serves both). The page backgrounds are now opaque Midnight gradients (no ghost shapes from the game behind).

**Responsive rules (all screens)**
- Centered column: the in-game top and bottom bars, Home (`.hcol`, up to 520 px), Levels (up to 440 px) and the bottom bar contents (up to 560 px) stay in the middle of tablets and desktops. Safe-area insets are honoured left and right as well as top and bottom.
- Board size: one pure function `Render.fit(W,H,top,bot,C,R,pad)` returns tile size and position; the tile cap grows with big screens (`max(92, 14% of the shorter side)`). A test runs it over a 12-device matrix (320x568 up to 1920x1080, portrait and landscape) and all eight board sizes and requires tiles of at least 32 px; another test checks that a phone turned sideways with the biggest board shows the "Turn your device upright" hint (tiles under 30 px) instead of tiny tiles.
- Mouse and keyboard: hover styles on devices that hover; shortcuts z (undo), h (hint), r (restart), Escape (Home), ignored on menus and inside text boxes.
- iOS and Android: `viewport-fit=cover`, `100dvh` where it matters, `mobile-web-app-capable` and `apple-mobile-web-app-capable` meta tags, touch callout off.

**Owner devices to test on (real-device checklist, queue Q7):** Nothing Phone (1), iPad 10th generation (Safari), 15.6 inch laptop. Cases: portrait and landscape, touch and mouse, sound unlock on iOS Safari (first tap), install to home screen, notch and home-bar areas.

**Method note (important for the next AI):** a real Chromium is available in the work session. `screenshots.py` (in this folder) loads the game file at phone, iPad and laptop sizes, shows Home, Levels and a game level, writes PNGs and prints page errors. This is a local render, NOT the claude.ai viewer; Google Fonts cannot load there (system font is used), which is why the only console error is a failed font request. View the PNGs before and after layout changes.
