# Vyro campaign scout report

Run: 2026-12-04, ~7:30 AM ET, by Scout (subagent run for Morpheus). Source: signed-in app.vyro.com session (default `openclaw` profile), one dedicated tab (targetId 00C8262F8C4BCB508F030AB15732CA9D). Read-only: five open-list cards, each card opened and its dialog text read (innerText of `[role=dialog]`), My campaigns page read. Nothing joined, submitted, acknowledged, typed, or changed. Each dialog was closed by navigating back to /campaigns.

## Ranked: open campaigns

Two campaigns are open for submissions. The other three are locked for new posts.

| # | Campaign | Ends | Paid | Rate/1M | Min len | Platforms | Collab | Footage | Joined | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **Beast Games Season 3** (MrBeast, Trailer - US) | 7d | 13% | $0.70 | 10 s (Reels only) | TikTok videos, YouTube Shorts, Instagram Reels and feed | Not allowed; stories not allowed | Frame.io click-through, "BG3 Trailer.mp4" (f.io/39kiIVo1, not opened) | no | **NEW this run.** Live and joinable, most runway and budget left. Rate is below the $1.00/1k standing-authorization floor. Requires #BeastGamesSeason3 and FTC #mrbeastpartner. Mandatory caption: "Beast Games: World Champions—launches on December 16, 2026, on Prime Video". Entertainment niche, not gaming. No exclusivity, clawback, or fee clause found. |
| 2 | **Marco Penge x APN** (APN, golf creator story) | **1d (warning)** | 0% (was 5%) | $1.05 | not shown in dialog (unverified) | YouTube Shorts, Instagram Reels only | Allowed; stories not allowed | Two YouTube source videos (f.io/1SMaRs-b, not opened) | no | Live and joinable, but ends in 1 day. Weak niche fit (golf and supplement). YouTube $350 of $350 available; Instagram $700 of $700 available. Caption must mention Marco Penge and APN. No unsupported product claims. |
| 3 | none | | | | | | | | | No third joinable campaign. |

## Avoid / locked

- **Guess the Mystery Man 3**: 1h left, 100% paid, $1.75/1k, 10 s min, Reels and TikTok, #epicpartner. Locked. Captain X clickbait, "Don't name the figure" rule, supplied footage only (f.io/C3NX4-4Q).
- **Guess the Mystery Man 4**: 1d left, 100% paid, $1.75/1k, 10 s min, #epicpartner. Locked. Same rules (f.io/ENMNJj2q).
- **Drive Around Earth In Lamborghini, Keep It!** (MrBeast): 8d left, 100% paid, $1.00/1k, 15 s min, collab not allowed, requires #mrbeast and #mrbeastpartner. Locked (f.io/LkM3sRUs).
- Mystery Man campaigns: no outside footage, no AI, and the clickbait rules require stating a guess without claiming to know who it is.

## Joined campaigns (My campaigns page, read this run)
- **The Drop: TikTok Edits**: submissions closed, 0m left, 4% paid, $0 earned. Unchanged.
- **The Lowdown: TikTok Edits (FX)**: submissions closed, 0m left, 3% paid, $0 earned, 1 submission. Unchanged. FX licensed footage still conflicts with the no-licensed-footage rule.
- **Meet Vyro**: submissions closed, 0m left, 1% paid, $0 earned. Unchanged.
- **CODM LIVESTREAM**: submissions closed, 0m left, 100% paid, $0 earned. Unchanged.
- Completed: Family Guy - Halloween Special, Total Drama Roblox: Sinjin, Call of Duty: Modern Warfare 4 (MrBeast DMZ). Not re-read in detail this run.

## Vyro-wide notice (needs William)
- Banner: Creator Terms & Conditions updated, effective **November 23, 2026**. Still not acknowledged. Not clicked. The updated terms were not read this run.

## Flags for Morpheus (decisions for William, not decided here)
1. **Marco Penge x APN ends in 1d.** Joinable. Meets the numeric standing-authorization checks (under 30% paid, footage supplied, $1.05/1k). Joining is Morpheus's decision per JOIN-PROCEDURE.md.
2. **Beast Games Season 3** is new. Its $0.70/1k rate fails the $1.00/1k standing-authorization floor, so it needs William's Accept under the older flow.
3. **Creator Terms** update (effective 11/23) needs William's review and Acknowledge.
4. **The Lowdown** is closed at 3% paid. Its FX licensed footage still conflicts with the no-licensed-footage rule.
5. **Automation wording (unchanged):** Vyro's rules ban "automated posting" but do not name scheduling tools. See PLAN.md.

## Ending within 3 days or over 80% paid
- Ends within 3 days (open and joinable): **Marco Penge x APN (1d)**.
- Ends within 3 days (locked): Guess the Mystery Man 3 (1h), Guess the Mystery Man 4 (1d).
- Over 80% paid: Guess the Mystery Man 3, Guess the Mystery Man 4, Drive Around Earth In Lamborghini (all 100%). All locked.
- Joined and ending within 3 days: none. Every joined campaign is closed.

## What changed since the last report (2026-12-03)
- **NEW: Beast Games Season 3** (MrBeast trailer, $0.70/1k, 7d left, 13% paid, live). Posted about 19h before this run.
- **Marco Penge x APN**: ends 2d → 1d, paid 5% → 0%, Instagram $646 → $700 of $700 available (YouTube unchanged at $350 of $350). The paid-percent drop is unexplained and unverified.
- **Guess the Mystery Man 4**: ends 2d → 1d. Still 100%, still locked.
- **Guess the Mystery Man 3**: ends 1d → 1h. Still 100%, still locked.
- **Drive Around Earth In Lamborghini, Keep It!**: ends 9d → 8d. Still 100%, still locked.
- **Joined**: no changes. All four live entries are closed and percentages are unchanged.
- **Terms banner**: still Nov 23 and unacknowledged.

## Method and scan limits
- One dedicated tab (targetId 00C8262F8C4BCB508F030AB15732CA9D). The accessibility snapshot was empty, so cards were located through page evaluate (innerText of the card button, abort if it contains "Join") and clicked by their card button. Dialog text came from `[role=dialog]` innerText after expanding "Show more".
- The browser URL lagged behind the open dialog on one read (the URL showed Mystery Man 3 while the dialog showed Mystery Man 4). Each reading was matched by the campaign title inside the dialog.
- Marco Penge minimum video length is not in the dialog (unverified).
- Footage links (f.io) were not opened, so durations and content are unverified.
- Vyro clipper-terms page and the updated Creator Terms were not read.
- Percentages and time-left values move between runs. Re-check before relying on any of them.
