# LUMEN Permanent Engineering & Design Rules

1. **Core Preservation (100% Strict):**
   - Preserve the existing LUMEN puzzle engine (`GENERATOR`, `GAME`, `LEVELDATA`, `SCORING`, `HINTS`, `NEARMISS`), tile-rotation math (`mrot`), light BFS propagation, win conditions, and all existing `SFX.*1` sounds (`turn1`, `connect1`, `allConnected1`, `blocked1`, `toggle1`, `undo1`, `hint1`) and `AMBIENT` sound 1 untouched.
   - Preserve the original Midnight color tokens (`#1A0B2E` top, `#26113F` mid, `#2E1A55` bottom, `#2A1A44` surface, `#FFFFFF` primary CTA / lit core, `#C9B8FF` light glow / accent, `#B9A4FF` lavender, `#A99CC9` dim text, `#F5C542` gold for coins/stars, `#121735` nav bar) and Black & White unlockable theme (`bw`).
   - Preserve all existing screen layouts (`Home`, `Levels`, `In-Game`, `Shop`, `Zen setup`) without altering their core structure.

2. **Visual & Theme Inheritance:**
   - All new screens, modals, drawers, and cards (Welcome Survey, Interactive Tutorial, Account Auth/Profile, upgraded Settings sections, Floating DEV Widget) MUST strictly inherit the app's exact background colors (`--bg`, `#1A0B2E` -> `#2E1A55`, `rgba(18,23,53,.94)`), font (`"Sora", system-ui, -apple-system, "Segoe UI", sans-serif`), border radii (`14px`–`30px` cards, `999px` / `22px` pills, `14px`–`18px` buttons/tiles), `1px solid var(--line)` borders, and glow-over-drop-shadow styling.

3. **Modularity, Touch Ergonomics & Feature Flags:**
   - Every new feature MUST ship as a self-contained sealed module communicating through `Bus` and reading/writing state via the unified `lumenState` manager (`STORE`).
   - Every new interactive control MUST be mobile and iPad touch-friendly with at least `48px` × `48px` tap targets (`min-height: 48px; min-width: 48px`) and accessible `aria-label` / visible text.
   - Every new feature MUST be wired into the central feature-flag configuration (`CFG.features` and `CFG.dev`) so the owner can toggle features on or off in real time to compare and decide what to keep or remove before launch.

4. **Verification Gate:**
   - Run `node run_tests.js lumen_v0.9.7_source.html` after every pass (all checks must pass).
   - Verify in a live browser preview at both mobile (`390×844` / `412×915`) and iPad (`820×1180`) viewports with zero console errors.
   - Commit to Git after each verified pass and log a 3-line summary in `progress.txt`.
