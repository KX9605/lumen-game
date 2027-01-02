# LUMEN — Core Game & Monetization Plan

> **Core Thesis:** Lumen's competitive edge is **calm, minimalist satisfaction** (pure B&W default, tactile tile rotations, clean glow, zero visual noise). Every product and monetization decision should protect **player trust**, **retention**, and **organic shareability** (Reels, TikTok, word-of-mouth).

---

## 1. Core Game Pillars

1. **Pure Minimalism:** Black & White (`bw`) is the default launch theme — crisp pure black (`#000000`) background, glowing white light paths, zero distractions. Midnight (`midnight`) and future themes are optional unlocks.
2. **Instant Clarity & Flow:** Players learn by doing in the 3×3 interactive tutorial (with the centered pixel cursor hand), then enter an 80-level handcrafted campaign with smooth escalating difficulty and breather levels every 5th board.
3. **Calm First, Challenge Optional:** The main campaign is **untimed** and **100% beatable with zero spend**. Stressful timers and competitive pressure never interrupt the core flow.
4. **Cross-Device Ready:** Responsive layout from phones (`390×844` / `412×915`) to iPad (`820×1180`) and desktop, with PWA support (`manifest.webmanifest`, network-first `sw.js`) and Capacitor packaging planned for Play Store & App Store.

---

## 2. Monetization Decision Matrix (First Principles & Second-Order Effects)

| Mechanism | Verdict | Price / Model | Why (First Principles & Second-Order Effects) |
|---|---|---|---|
| **Pay-to-Win Mechanics** | **NO** | Never | Puzzle players immediately uninstall if a level feels rigged to sell hints. Destroys App Store ratings and organic sharing. |
| **Subscriptions** | **NO (at launch)** | Avoid for now | A single-player calm puzzle game lacks recurring live-ops content to justify monthly billing. Players resent "renting" a puzzle game. |
| **One-Time "Lumen Plus" Unlock** | **YES (Primary)** | **$3.99** one-time *(test $2.99–$4.99)* | Replaces "Ad-Free" (since we have no forced ads) with real value: **All 4 Launch Themes + Cross-Device Cloud Save Sync + Starter Pack (`+500 coins`, `+25 hints`, `+25 undos`)**. Future seasonal/special themes stay separate to protect LTV. |
| **Coin Packs** | **YES (Secondary)** | **$0.99 / $2.99 / $4.99** | Optional shortcut for unlocking cosmetic themes (*Firefly Garden*, *Deep Sea*, future packs), glow styles, and campaign Hint/Undo packs. Every campaign level remains 100% solvable free. |
| **Rewarded Ads (`Free Coins +30`)** | **YES (Voluntary Only)** | 30 coins/ad, 1–5/day cap | Strictly opt-in only — zero forced interstitials between calm levels. |
| **Unlimited Hints in Campaign** | **NO** | Keep in **Zen Mode** only | Unlimited hints in the campaign kills the "aha!" satisfaction loop and removes the value of earned coins/hint packs. Zen Mode stays unlimited as a stress-free sandbox. |
| **Timed Levels & Leaderboard** | **Optional Mode Only** | Phase 2 (**Daily Speedrun**) | Timers ruin the relaxing brand promise if placed in the main campaign. Offering **1 shared Daily Speedrun board per day** with a leaderboard drives retention and social sharing without harming calm players. |

---

## 3. Recommended Economy & Pricing Tiers

- **Earned Free Currency (Campaign & Daily):**
  - Level win: coins scaled by 1–3 stars
  - First-launch welcome survey bonus: `+50 coins`
  - Daily Puzzle completion bonus
  - Opt-in Rewarded Ad: `+30 coins` (up to 5/day)
- **Shop Sinks:**
  - **Themes:** **Black & White** (default, free), **Midnight** (free), **Firefly Garden** (`400 coins`), **Deep Sea** (`400 coins`), plus future packs (*Amber Dusk*, *Neon Laser*, *Aurora*, *Constellation*, *Daylight*)
  - **Glow / Pipe Styles (Planned):** *Soft Glass*, *Crisp Neon*, *Thin Wire*
  - **Boost Packs:** 3 Hints (`90 coins`), 5 Undos (`50 coins`)
- **In-App Purchases (Store Launch):**
  - **Lumen Plus ($3.99 one-time):** Unlocks all current & future themes + glow styles, Cloud Save Sync across devices, Daily Puzzle Archive, and Starter Pack (`+500 coins`, `+10 hints`, `+10 undos`)
  - **Small Coin Pack ($0.99):** 250 coins
  - **Medium Coin Pack ($2.99):** 900 coins
  - **Large Coin Pack ($4.99):** 1,800 coins

---

## 4. Phased Launch Roadmap

### Phase 1 — Launch Foundation (Current)
- 80 campaign levels (clamped at level 80 max), Zen Mode (unlimited hints), Daily Puzzle
- Black & White (`bw`) default theme + dynamic `theme-color` status bar
- Onboarding: Welcome Survey + Interactive 3×3 Tutorial (with centered pixel cursor hand)
- Local save + Supabase Auth/Cloud Save backup
- Network-first PWA (`sw.js`) deployed on GitHub Pages

### Phase 2 — Store Release Prep
- Set `CFG.dev = false` for production build
- Wire AdMob / AppLovin rewarded ad SDK to `Free Coins +30`
- Add `Terms of Service` link alongside `privacy.html`
- Generate store app icons (192×192, 512×512, adaptive) & splash screens
- Package with **Capacitor** for Google Play Store & Apple App Store
- Implement **Lumen Plus ($3.99 one-time)** IAP

### Phase 3 — Retention & Organic Growth
- **Asymmetric Viral Referral Loop (Reminder):**
  - **Sender:** Unlocks 1 Premium Theme (*Firefly Garden*) per verified friend invite (keeps *Deep Sea* & future themes paid).
  - **Receiver (Friend):** Gets **`+200 coins + 3 hints`** welcome gift — zero resentment, still motivated to invite *their* friends for *Firefly Garden*.
  - **Anti-Abuse (Phase 2/3 w/ Supabase):** Enforce `1 referral claim per account` server-side + disable raw JSON save import in production (`CFG.dev = false`) so players can't fake invites/coins.
- **Daily Speedrun Leaderboard** via Supabase (1 shared board per day, shareable completion card)
- **2–3 New Minimalist Themes** to reward long-term play & fuel coin packs
- **Reels / TikTok Hooks:** Short satisfying B&W "one-tap completes the whole circuit" clips (no paid ads required)


---

## Economy Pacing, Rewarded Ads & Pre-Launch Controls (Added 2026-12-31)

- **Theme Price & Earn Time Estimate (`1,500` coins/theme):**
  - Avg casual player (~3–4 levels/day ≈ `60` coins + 1 Daily Puzzle `40` coins + 1–2 rewarded ads `30–60` coins) ≈ **`130–160` coins/day**.
  - Estimated time to unlock 1 theme for free: **`~10–12` days** with ads, or **`~17–20` days** without ads.
- **Daily Puzzle:** Strictly **`1` per day**, suggested reward **`40` coins** (~2× a normal level) to build daily retention without inflating the economy.
- **Rewarded Ads Cap:** Target **`3` ads/day** (instead of `5`) to protect coin-pack & Lumen Plus margins.
- **Ad Button Copy:** Use honest labeling — e.g., **`Watch Ad (+30)`** or **`Free Coins · Ad`** with a small video/gift icon so players never feel misled.
- **Ad Mediation:** Use a mediation SDK (**AdMob Mediation**, **AppLovin MAX**, or **Unity LevelPlay**) so multiple ad networks bid in real time for the highest **eCPM** (payout per 1,000 ad views).
- **High-Intent Optional Ad Moments:**
  1. Out of hints → *"+1 Hint (Ad)"*
  2. Out of undos → *"+2 Undos (Ad)"*
  3. Level win screen → *"2× Coins (Ad)"*
  4. Daily Shop/Home bonus → *"Watch Ad (+30)"*
- **Zen Mode Hybrid Option:** Keep small boards (`3×4`, `4×5`) free; consider unlocking large/custom boards (`5×6` → `7×9`) with **Lumen Plus** for extra ongoing value.
- **Pre-Launch Controllables:**
  - `CFG.econ` values (rewards, prices, daily ad cap).
  - `CFG.features` A/B toggles.
  - Analytics event hooks (`level_complete`, `daily_complete`, `ad_watched`, `shop_open`, `paywall_view`, `purchase_success`, `theme_equip`).


---

## Behavioral Limited-Time Offer (Added 2027-01-01)

- **Trigger (Intent-Based, Not Day 1):**
  - Only surface after proven engagement + buying intent (e.g., `3+` play sessions **and** clicked **Lumen Plus** at least once *or* lingered near locked themes `2+` times).
- **Guardrails (Trust & Margin):**
  - **Real one-time timer** (e.g., `24` hours stored via `offerExpiresAt` — never resets when expired, no fake urgency).
  - **Modest, believable discount** (`25–30%` off, e.g., `\$3.99 → \$2.99`, *or* extra starter hints/coins at full price) so full price still feels fair.
  - Keep behind a **`CFG.features` toggle** to A/B test post-launch against real conversion metrics.


---

## Limited-Time Free Theme Trial (Endowment Effect — Added 2027-01-01)

- **Why:** Letting players *actually play* with **Firefly Garden** or **Deep Sea** builds far stronger desire than a static Shop card — **without** cheapening your full price (`\$3.99` / `1,500` coins).
- **Flow:**
  1. Offer a **one-time `24h` (or `5`-level) free trial** of 1 locked theme after early activation (e.g., Level `6–10` or Session `2+`).
  2. Show a clear, honest **`Trial · Xh left`** indicator while active so expiry never feels like a surprise ambush.
  3. On expiry, smoothly revert to their previous theme with a calm prompt to unlock permanently at **full price** (Lumen Plus or `1,500` coins).
- **Test later:** Reserve a `25%` off second-chance offer strictly for post-launch testing if real data shows high trial enjoyment but low full-price conversion.
