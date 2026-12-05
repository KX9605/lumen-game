# Lumen: start here (for Antigravity or any AI tool)

1. Read LUMEN_WORKLOG.md first. Its "Where I stopped" section is the exact next step.
2. Read LUMEN_HANDOFF.md for the rules, modules, tests and decisions.
3. Read LUMEN_DESIGN.md for the visual system.
4. Game: lumen_v0.9.7_source.html (single file, open in a browser; add #test to the address to run the checks in the browser).
5. Checks: `node run_tests.js lumen_v0.9.7_source.html` (must print RESULT: ALL PASS; 49 checks).
6. Screenshots: `python3 screenshots.py lumen_v0.9.7_source.html` (needs Python Playwright and Chromium). Look at the PNGs before and after any layout change.
7. Solver data: solve.py and dump.js regenerate the true-minimum data if the level generator changes.

Rules: edit one module at a time, never rewrite the file; run the checks after every change; keep "Perfect" on the 3-star win card; sound 1 of tile turning, sound 1 of tiles connecting and sound 1 of all tiles connected are permanent (never edit them); no tutorial until the owner says so.
