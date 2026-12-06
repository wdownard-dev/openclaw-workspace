# Vyro campaign scout report

Run: 2026-12-06, ~7:30 AM ET, by Scout (subagent run for Morpheus). Source: signed-in app.vyro.com session (default `openclaw` profile), one dedicated tab (targetId 09D832588A803E534147C2671B14D74C; the previous run's tab E6D9B11CF7EC419FB14AF4BF55A12C45 no longer existed). Read-only: the open list was read from the page, each card opened and its dialog text read (after "Show more"), then My campaigns read. Nothing joined, submitted, acknowledged, typed, or changed. Dialogs closed with Escape. No "Load more" control on the list (5 cards total).

## Ranked: open campaigns

| # | Campaign | Ends | Paid | Rate/1M | Min len | Platforms (dialog) | Collab | Footage | Joined | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **All's Fair Season 2 - FINALE** (Hulu/Disney, posted 18h ago) | 13d | 3% | $2.00 CPM | 15 s | TikTok videos, YouTube Shorts, Instagram Reels | Not allowed; stories not allowed | Frame.io folder "finale" (f.io/cSFY42hP, not opened) | no | Best runway and rate, TikTok accepted. **Risk flag:** footage is Disney/Hulu licensed TV content, which conflicts with the project's no-licensed-footage rule. Required #AllsFair #HuluPartner; caption "Season 2 of All's Fair is now streaming on Hulu...". Max $1,000/post; 5,000-view minimum. Scripted drama, not gaming. Not joinable without Morpheus/William decision. |
| 2 | **Beast Games Season 3 Trailer** (MrBeast, global) | 5d | **67%** | $0.70 CPM | 10 s (Reels only) | TikTok videos, YouTube Shorts, Instagram Reels and feed | Not allowed; stories not allowed | Frame.io "BG3 Trailer.mp4" (f.io/39kiIVo1, not opened) | no | TikTok accepted. Budget mostly gone; may lock soon. Rate is below the $1.00/1k authorization floor. Required #BeastGamesSeason3 #mrbeastpartner; mandatory caption "Beast Games: World Champions—launches on December 16, 2026, on Prime Video". Appeared in the list this run; not in the last report. |
| 3 | **Beast Games Season 3 Trailer - US** (MrBeast) | 5d | 6% (was 5%) | $0.70 CPM | 10 s (Reels only) | Instagram Reels and feed only (no TikTok, no Shorts in dialog) | Not allowed; stories not allowed | Same Frame.io file (f.io/39kiIVo1) | no | Not usable for a TikTok-only plan. Same caption and hashtag rules as #2. |

## Avoid / locked / not on list

- **Drive Around Earth In Lamborghini, Keep It!** (MrBeast): locked for submissions, 6d (was 7d), 100% paid, $1.00 CPM, 15 s min, collab not allowed. Unchanged otherwise.
- **Marco Penge x APN**: no longer on the open list (last run: 1h left, 0% paid). Status unverified.
- **Guess the Mystery Man 4**: no longer on the open list (last run: 1h left, 100% paid, locked). Status unverified.
- **Guess the Mystery Man 3**: still not on the open list (status unverified).

## Joined campaigns (My campaigns, read this run)
- **The Drop: TikTok Edits**: submissions closed, 0m left, 4% paid, $0 earned. Unchanged.
- **The Lowdown: TikTok Edits (FX)**: submissions closed, 0m left, 3% paid, $0 earned. Unchanged. FX licensed footage still conflicts with the no-licensed-footage rule.
- **CODM LIVESTREAM**: submissions closed, 0m left, 100% paid, $0 earned. Unchanged.
- No joined campaign is open. No change in days left, percent paid, or rules.

## Vyro-wide notice (needs William)
- Banner: Creator Terms & Conditions updated, effective **November 23, 2026**. Still not acknowledged. Not clicked. Updated terms not read this run.

## Flags for Morpheus (decisions for William, not decided here)
1. **All's Fair S2 FINALE** has the best runway and rate for TikTok, but its footage is licensed Disney/Hulu TV content. That conflicts with PLAN.md's rule. Needs William's decision before any join.
2. **Beast Games Season 3 Trailer (global)** is 67% paid with 5d left. Its $0.70/1k rate fails the $1.00/1k floor, so it needs William's written Accept under the older flow.
3. **Creator Terms** update (effective 11/23) still needs William's review and Acknowledge.
4. **Automation wording (unchanged):** Vyro's rules ban "automated posting" but do not name scheduling tools. See PLAN.md.

## Ending within 3 days or over 80% paid
- Ends within 3 days (open): none. Closest: Beast Games (both) at 5d.
- Over 80% paid (open): none. Beast Games global is at 67%, the highest open figure.
- Locked and over 80%: Drive Around Earth (100%).
- Joined and ending within 3 days: none.

## What changed since the last report (2026-12-05)
- **NEW: All's Fair Season 2 - FINALE**: $2.00 CPM, 13d left, 3% paid. Posted 18h ago.
- **NEW to this report: Beast Games Season 3 Trailer (global)**: $0.70 CPM, 5d left, 67% paid. Posted 3d ago, so it may have been missed in the last scan. Treat as new to the report, not necessarily new on Vyro.
- **Beast Games Season 3 Trailer - US**: 6d → 5d left; paid 5% → 6%. Rate and rules unchanged.
- **Drive Around Earth In Lamborghini, Keep It!**: 7d → 6d left. Still 100%, still locked.
- **Marco Penge x APN** and **Guess the Mystery Man 4**: dropped from the open list. Status unverified.
- **Guess the Mystery Man 3**: still off the list.
- **Joined campaigns**: no changes.
- **Terms banner**: still Nov 23 and unacknowledged.

## Method and scan limits
- One dedicated tab (targetId 09D832588A803E534147C2671B14D74C). The accessibility snapshot was empty, so cards were located by page evaluate (visible element whose text matched the title, excluding any "Join") and clicked. Dialog text came from `[role=dialog]` innerText after expanding "Show more".
- Filter mismatch once: a broad title match opened an unrelated campaign ("I recreated Hunger Games in real life"). Closed without action; not recorded.
- Footage links (f.io) were not opened, so durations and content are unverified.
- Vyro clipper-terms page and the updated Creator Terms were not read.
- Percentages and time-left values move between runs. Re-check before relying on any of them.
