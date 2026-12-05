# LUMEN: Design System (DESIGN.md)

Version 3. Built from the owner's two chosen inspirations: the **Levels** screen (glowing numerals, gold stars, padlocked levels, set headers with progress) and the **Home** screen (deep purple night, glowing board preview, Continue pill, Zen pill, Daily and Free Coins chips on the left, four-tab bottom bar). No road map anywhere.

Status: PARTLY BUILT (v0.9.1): Midnight theme, Levels grid, back arrow in game, Continue rule. Home was redesigned by the assistant in v0.9.1 as a "living Home" (see handoff section 16); where section 7.1 below differs from that, section 16 wins. NOT built yet: in-game restyle (coin pill, win card, board colors), Daily, Zen preview, reduce-motion, Settings toggles for music and effects. Build only after the owner says "go", one sealed module at a time (see LUMEN_HANDOFF.md, sections 2 and 3).

---

## 1. Decisions

1. **One brand look: Midnight, a deep purple night.** Default and only brand theme.
2. **Black and White** is one unlockable variant of the same layout.
3. **Daylight (pastel) is dropped.** It looked cheap and hid the light that defines the game.
4. **No road map.** Levels is a plain grid of glowing numerals.
5. **Neon Laser is retired.** Its cyan glow becomes Midnight's light colour.

## 2. Brand

- Name: Lumen, wordmark in white with a soft glow.
- Tagline: "Turn the tiles. Light the whole board."
- Feeling: a quiet night room with one bright line of light moving through it.
- The word LUMEN appears only on the first-launch splash, never as decoration on Home.

## 3. Colour tokens (Midnight)

| Token | Value | Use |
|---|---|---|
| bg-top | #1A0B2E | top of every screen |
| bg-mid | #26113F | middle |
| bg-bottom | #2E1A55 | violet glow at the bottom edge (seen behind Continue) |
| surface | #2A1A44 | unlit tiles, cards, board panel |
| border | rgba(255,255,255,0.12) | outlines, panel edge |
| text | #FFFFFF | titles, level numbers |
| text-dim | #A99CC9 | labels, sub-labels, locked numbers at 35% |
| lavender | #B9A4FF | set headers ("BEGINNER"), active tab dot |
| light-core | #FFFFFF | lit pipes, lit letters, level numerals |
| light-glow | #C9B8FF | halo around light and the current level |
| light-hot | #7CE7FF | rare: source tile pulse and win flash only |
| gold | #F5C542 | coins and earned stars only |
| cta-bg | #FFFFFF | Continue button |
| cta-text | #1A0B2E | text on Continue |
| nav-bg | #121735 | bottom bar (navy-violet, as in the Levels screenshot) |

Rules: lit is always brighter than unlit (check in grayscale). Violet is glow and atmosphere. White carries meaning. Gold is reserved for coins and stars, so it always means "reward".

## 4. Black and White variant (unlockable)

Same layout. bg #000000 to #0B0B0B; surface #1A1A1A; light-core and light-glow white; text-dim #9A9A9A; gold replaced by white for coins and stars. Price: placeholder 300 coins (handoff, D2).

## 5. Type, shape, space

- Font: Sora (already in the game). The inspirations use a clean grotesque; Sora is close. Decide at build time whether to keep Sora (recommended, already loaded).
- Sizes: screen title 28/700 (Levels title "Levels" is 26/400, light, as in the screenshot); set header 16/700 caps with 0.08em tracking; section sub-label 13/400; body 15/400; label 12/600; big level numeral 34/400 with glow.
- Primary button text: uppercase, 0.04em tracking. Everything else sentence case.
- 8 px grid. Side padding 20. Card padding 16.
- Radius: pills 999, cards 20, tiles 14, bottom bar top corners 24.
- Touch targets at least 48 by 48.
- Depth comes from glow and blur, never from drop shadows.

## 6. Components

**Continue button.** White pill, full width up to 320, height 64. Line one "CONTINUE" with a small play triangle. Line two "Level 17" in the dark sub-label colour. Slow breathing glow, 5 s cycle. Press: scale 0.96, 100 ms.

**Zen button.** Outlined pill, height 56, 1.5 px border at 35% white, lotus icon, label "ZEN MODE" in lavender, sub-label "No timer, no stars" (new, helps the choice).

**Quick chips (Daily, Free Coins).** Left column, 56 round, outlined with a soft violet ring and glow, icon centred, label beneath. Keep them left of the board: the board panel starts at about 20% of screen width, so the column never overlaps it at 360 px or wider. Status line when useful ("Ready", "+30"). A dot only when there is new content.

**Coin pill.** Top right. Coin stack icon, amount in white, gold plus button that opens Shop. Count-up on change.

**Header.** Avatar (44 round, top left), greeting beside it in text-dim ("Good evening"). Greetings: Good morning, Good afternoon, Good evening, Still up? after midnight.

**Board preview panel.** Rounded panel (surface, border), about 78% of width, square. Holds the real board of the level Continue opens, dimmed, non-interactive. Fades out at the bottom edge into bg-mid.

**Bottom bar.** Four equal tabs: Home, Levels, Shop, Settings. Icon with label under it. Active tab: white icon and label, small white dot beneath (as in the Home screenshot). Inactive: text-dim at 60%.

**Level numeral (grid).** No box, no tile. The number itself glows.
- Done: white numeral with glow; below it a row of three stars. Earned stars are gold filled, unearned are gold outline at 40%.
- Current (next to play): white numeral with a stronger halo and the breathing glow.
- Locked: numeral at 35% opacity with a small padlock below, and no stars.
- Grid: four columns, row gap 28, column gap 12, centred.

**Set header.** Left: set name in lavender caps (BEGINNER). Right: progress in gold sub-label ("12 of 20 completed"). Sits above its grid, with 32 px space before the next set.

**Shop card.** Preview of a 3 by 3 sample board in that theme, name, and price, "Owned" or "In use". Boost rows: hints and undos with coin price.

**Toast.** One line above the bottom bar, 2.8 s.

**Win card.** Stars appear one by one with a small glow. Title "All lit" (Perfect at 3 stars). Moves and score below. One primary button, "Next level". Zen: "Nicely done" and "Another board".

## 7. Screens

### 7.1 Home (from the inspiration)
Top to bottom: header row (avatar, greeting, coin pill). Left column of quick chips, board preview panel on the right of it. Continue pill. Zen pill. Bottom bar.
- Continue opens the first unfinished, unlocked level. (The inspiration shows "Level 17" on Home and the Levels screen shows 13 as the first unlocked unfinished level. These disagree. Rule: Continue must match the highest unlocked level that is not yet finished.)
- Under the board panel, a thin progress line: "Beginner 12 of 20".

### 7.2 Levels (from the inspiration)
Top bar: back arrow (left), title "Levels", coin pill (right). Then the set blocks: Beginner (1 to 20), Intermediate (21 to 40), Advanced (41 to 60), Expert (61 to 80), each with its header and grid. The page opens scrolled to the first unfinished level, which glows. Tapping a finished or current numeral plays it. Locked numerals do nothing except a short toast: "Finish level 13 first".

### 7.3 In-game (Midnight)
- Top: back arrow, "Level 17" (left), coin pill (right).
- Status row: "4 / 48 lit" with a small white bulb icon in the centre, moves counter on the right ("18" large, "MOVES" small beneath). In Zen, hide the counter and show "Zen 5 by 6".
- Board panel: rounded surface panel. Unlit pipes in dim steel violet (#4A3A6E). Lit pipes in white with a light-glow halo and a slow flowing dash along lit arms. Bulbs white when lit, violet ring when not. The source tile has a light-hot pulse.
- No "Goal" line after the tutorial. No instruction line after level 3.
- Bottom bar (nav-bg): Undo (with count badge), Hint (with count badge), Restart, Sound. Shop is reached from the coin pill.
- Badges: small white circles with dark numbers. "∞" in Zen.

### 7.4 Shop
Coin balance large at top. Section "Themes" (Midnight owned, Black and White with price). Section "Boosts" (3 hints, 5 undos). Section "Free coins" (Watch an ad, with "N left today").

### 7.5 Settings
Sound (music and effects toggles), Vibration, How to play, Reduce motion, Developer tools (only when CFG.dev is on), About and version.

### 7.6 Zen setup
Title, one line ("Unlimited hints and undos. No stars, no counting."), steppers for columns (3 to 7) and rows (4 to 9), a live mini preview of the board, Start button.

### 7.7 Daily
Today's board, a week strip, reward note. Until built, the Daily chip reads "Coming soon" and does nothing else.

## 8. Motion

- Breathing glow: Continue button and the current level numeral, 5 s cycle, scale 1.00 to 1.015, halo 60% to 100%.
- Light flow: dashes move along lit pipes in the direction of the light.
- Screen change: fade plus 8 px rise, 220 ms.
- Press feedback: scale 0.96, 100 ms.
- Reduce motion: stop breathing and flowing dashes; keep instant state changes.

## 9. Sound

- Ambient: sound 1 of ambient (slow pad plus soft bells). Louder on Home, quieter in play, follows the Sound toggle.
- Effects keep their permanent names: sound 1 of tile turning, sound 1 of tiles connecting, sound 1 of all tiles connected. Never edit a sound 1.
- A new UI tick will be added later as a numbered sound.

## 10. Accessibility

- Text contrast at least 4.5:1 on every screen (text-dim checked against bg-top).
- Lit versus unlit by brightness; check in grayscale. Locked numerals are shown with a padlock, not only by fading, so they do not depend on colour alone.
- Touch targets at least 48 px; every icon has a label and a screen-reader name.
- Reduce motion and haptics switches. Text follows the system size.

## 11. Psychology (used honestly)

Used: visible progress and a clear next step (the glowing current numeral and Continue); a small daily ritual (time-of-day greeting); a calm loop (breathing light, ambient sound); instant reward feedback (coin count-up, stars appearing); a gap to chase (2 stars versus 3, with no "perfect" pressure outside the tutorial); the "so close" moment followed by an easy level.
Not used: streak loss, countdowns, forced ads, notification dots for features that do not exist, hidden prices.

## 12. What changes in the game (when the owner says go)

1. Default theme becomes Midnight (section 3). Remove Neon Laser and Daylight from the theme list.
2. Home: remove the road map (retire HOMEMAP). Add the left chip column, the board preview of the Continue level, the progress line, and the Continue rule in 7.1.
3. Levels: replace the road with the grid in 7.2 (glowing numerals, star rows, padlocks, set headers with progress).
4. In-game: restyle to Midnight as in 7.3. Keep Undo, Hint, Restart, Sound. Move Shop to the coin pill.
5. Keep all sealed modules and tests. Add checks: every screen renders, every control has a label, Continue opens the first unfinished unlocked level, locked numerals cannot be played, lit contrast meets the threshold.

## 13. Open decisions for the owner

1. Continue rule: first unfinished unlocked level (recommended). This means Home must say "Level 13" in the inspiration, not "Level 17".
2. Home board preview: the real Continue level (recommended) or decorative.
3. Black and White unlock at launch (recommended: keep, it costs little).
4. Keep Sora as the font (recommended).
