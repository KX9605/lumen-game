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
