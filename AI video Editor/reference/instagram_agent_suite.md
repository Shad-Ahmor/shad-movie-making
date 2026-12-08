# Instagram Agent Suite (All 13 Skills Integrated)

Every Instagram growth, scripting, captioning, humanizing, carousel, story, engagement, and analytics workflow bundled into `puppet-motion-studio`. All copy and scripts pass through `/ig-human` before presentation, and **nothing is ever auto-posted or scraped**.

---

## 1. `/ig-reel` — Hook Scoring, Beat Sheet & Safe Zone
- **Tools:** `scripts/ig/hooks.json` (26 formulas), `scripts/ig/hookscore.py`, `scripts/ig/beats.py`
- **Commands:**
  ```bash
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/hookscore.py hooks.txt
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/beats.py script.txt --target 30
  ```
- **Rules:**
  - Generate **3 hooks** from different formulas in `hooks.json` + score with `hookscore.py` (must score ≥ 50; reject greetings, preambles, or "stop scrolling").
  - Run `beats.py` to enforce: hook ≤ 3s, no beat > 4s, concrete markers, and closing-to-opening loop word echo.
  - On-screen text is written separately (≤ 6 words/card, up at Frame 1). Safe zone on `1080×1920`: keep text inside `y = 230..1440` and leave the **right 230px** and **bottom 300px** clear of Instagram UI overlays.

## 2. `/ig-human` — De-Slop & 5-Check Humanizer (Mandatory Gate)
- **Tools:** `scripts/ig/humanize.py`, `scripts/ig/detect.py`, `scripts/ig/slop.json` (154 stock words, 18 invisible char classes, 11 typographic swaps, 16 structural tells)
- **Commands:**
  ```bash
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/humanize.py draft.txt -o clean.txt --report
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/detect.py draft.txt clean.txt
  ```
- **Rules:**
  - Run before presenting **any** Reel script, caption, carousel text, comment, reply, or DM.
  - Automatically strips invisible characters, em-dashes, curly quotes, and stock AI slop. Manually rewrite flagged structural tells (`not just X, it's Y`, rule-of-three triads, shouted words, reflex bait).
  - Requires `PASS` (`overall ≥ 70` and no single check `< 55` across Burstiness, Specificity, Slop Density, Fingerprint, Voice).

## 3. `/ig-caption` — Feed Cut Preview & 5-Tag Linter
- **Tool:** `scripts/ig/caption.py`
- **Command:**
  ```bash
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/caption.py caption.txt --keywords "term1,term2"
  ```
- **Rules:**
  - **Job A (Reel):** Video already carries the hook → first `125 chars` = plain ask + context (never compete with the video hook).
  - **Job B (Carousel / Photo):** Line 1 = the hook (concrete, short, cliff cutoff).
  - Max **5 targeted hashtags** (Instagram Dec 2025 cap; cut `#viral`/`#fyp`). Place natural search phrases inside the body. **Zero URLs** in caption; **one ask only** (e.g., `Comment KEYWORD`).

## 4. `/ig-viral` — Niche Outlier Swipe File
- **Tool:** `scripts/ig/swipe.py`
- **Command:**
  ```bash
  python3 ~/.gemini/config/skills/puppet-motion-studio/scripts/ig/swipe.py captured.tsv --out ~/.claude/instagram/swipe.md
  ```
- **Rules:** Rank niche reels by **outlier multiple** (`views / account median`, ≥ 3x = signal), never raw views. Inspect 6–12 accounts (4 direct, 4 adjacent, 2–4 outsized) manually/read-only (never scrape or log in). Extract over-indexing formulas and adapt 3 concrete hooks for `/ig-reel`.

## 5. `/ig-carousel` — 1080×1350 Swipe Decks
- **Rules:** Use for step-by-step frameworks, lists, or before/afters worth screenshotting (6–10 slides, `1080×1350` 4:5).
  - **Slide 1 (Cover):** ≤ 6 bold words, centered inside `120px` outer safe margin (survives grid crop).
  - **Slide 2 (Stake):** Standalone (Instagram may serve Slide 2 first on re-distribution).
  - **Body Slides:** 1 idea per slide, ≤ 25 words, numbered (`3/8`), handle in corner. **Recap slide** = standalone screenshot magnet. Pair with a **Job B** `/ig-caption`.

## 6. `/ig-story` — Daily 3–7 Frame Story & Honest DM Funnel
- **Rules:** `1080×1920`, text inside `y = 250..1600`.
  - Frame 1: face or hand in motion (never plain text on colored background).
  - Frames 2–3: process, proof, or mistake.
  - Frame 4: **1 sticker** (Poll for volume, Question Box to harvest exact audience words for `/ig-reel` #16, Quiz for myths, Link when real).
  - Frame 5: answer/close. DM funnel rule: **they act first, then you reply**. Never repost feed posts to Stories with no context.

## 7. `/ig-profile` — 100-Point 12-Part Profile Audit & Fix-First Rewrite
- **Tool:** `scripts/ig/rubric.json` (12 items, 100 pts)
- **Rules:** Score honestly against `rubric.json`, then rewrite in descending points-lost order:
  1. **Name field (30 chars):** `{Name} | {searched specialty}`
  2. **Bio line 1 + 150 chars:** Who it's for + what changes + 1 proof/offer.
  3. **Pinned 3:** Best proof, clearest offer/pillar, best intro.
  4. **Highlights (4–6):** Named after buyer questions (`Start Here`, `Proof`, `How It Works`, `FAQ`).
  5. **1 Link** matching bio promise + **Grid Covers** (4-word readable covers).

## 8. `/ig-plan` — Weekly Control Room & Engagement Round
- **Rules:** Output weekly plan to `~/.claude/instagram/plan.md` reading `voice.md`, `swipe.md`, and `log.md`.
  - 4–5 feed posts/week (≥ 3 Reels; mix **Proof**, **Teach**, **Opinion**, **Story**, **Offer** — never two of the same back-to-back), paired with formula IDs from `hooks.json`.
  - Daily 20-min engagement round **before posting** across 10 accounts (**5 reach**, **3 peers**, **2 buyers**) handed to `/ig-comment`.

## 9. `/ig-comment` — 9-Type Human Comments
- **Rules:** 1–3 sentences max; zero generic openers (`"Great post"`, `"🔥🔥🔥"`), zero pitching, never restate the Reel. Pick from 9 types (`1 Datum`, `2 Missing case`, `3 Respectful disagree`, `4 Extend one line`, `5 Real question`, `6 Receipt`, `7 Correction`, `8 Reframe`, `9 One-liner`), provide 2 distinct options, run through `/ig-human`, and track weekly targets in `log.md`.

## 10. `/ig-reply` — Comment Triage & Video-Reply Loops
- **Rules:** Sort incoming comments into 6 buckets in priority order: `KEYWORD` → `LEAD` → `SUBSTANCE` → `QUESTION` → `SUPPORT` → `NOISE`.
  - Answer leads publicly in full (one subtle help offer at end). Ignore/hide abusive haters (replying feeds them reach).
  - Flag high-signal `QUESTION` comments to turn into a **Reply-with-Reel** via `/ig-reel` (formula #16).

## 11. `/ig-dm` — Trigger-Based DMs & 2-Step Follow-Ups
- **Rules:** Only 3 valid DMs: **1. Hand-raised keyword/story reply** (deliver promised link/asset immediately in Message 1 with no gate + 1 four-word question), **2. Warm approach** (after weeks of genuine commenting, 2–4 sentences, give before asking, no link/calendar in msg 1), **3. Collab pitch** (4 lines: watched work, specific idea, what they get, what's needed). Max **2 follow-ups** (`+4 days` new value, `+10 days` close-the-loop). Never automate cold outreach.

## 12. `/ig-repurpose` — 1 Long Asset → 1 Week of Posts
- **Rules:** Read the full asset and extract standalone **Claims, Numbers, Stories, Mechanisms, Mistakes, Quotable Lines** (never summarize). Route Claims/Stories/Mistakes → Reels (`puppet-motion-studio` + `/ig-reel`), Mechanisms/Lists → `/ig-carousel`, Quotes → `/ig-story`. Draft one post at a time using varied formulas from `hooks.json`.

## 13. `/ig-audit` — Outlier & Sends-Per-Reach Post-Mortem
- **Rules:** Measure **Outlier Multiple** (`views / median`), **Non-Follower Reach %**, **Hold @ 3s**, **Avg Watch Time**, **Sends per Reach** (`shares / reach`), and **Follows per Reach**. Rank by outlier multiple & sends/reach (not raw views). Separate **Hook Problem** (low views / low 3s hold) from **Profile Problem** (high views, low follows → route to `/ig-profile`), then feed insights to `/ig-plan` & `/ig-viral`.

