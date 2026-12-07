# Vyro campaign scout report

Run: 2026-12-07, ~7:30 AM ET, by Scout (subagent run for Morpheus). Source: signed-in app.vyro.com session (default `openclaw` profile), one dedicated tab (targetId 975C476744C2B2472F253F219570BFF9; the previous run's tab 09D832588A803E534147C2671B14D74C no longer existed). Read-only: the open list was read from the page, each card opened and its dialog text read (after "Show more"), then My campaigns read. Nothing joined, submitted, acknowledged, typed, or changed. Dialogs closed with Escape. The list shows 4 cards and has no "Load more" control.

## Ranked: open campaigns (joinable now)

| # | Campaign | Ends | Paid | Rate | Min len | Platforms (dialog) | Collab | Footage | Joined | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **All's Fair Season 2 - FINALE** (Hulu/Disney) | 12d | 11% (was 3%) | $2.00 per 1K ($2,000 per 1M) | 15 s | TikTok videos, YouTube Shorts, Instagram Reels | Not allowed; stories not allowed | Frame.io folder "finale" (f.io/cSFY42hP, not opened) | no | Best runway and rate with TikTok accepted. **Risk flag:** footage is Disney/Hulu licensed TV content, which conflicts with the project's no-licensed-footage rule. Required #AllsFair #HuluPartner; mandatory caption "Season 2 of All's Fair is now streaming on Hulu and Hulu on Disney+ for bundle subscribers." Brief bars licensed songs and third-party IP, and says Disney may withdraw the license. Max $1,000/post; 5,000-view minimum. Scripted drama, not gaming. Not joinable without a Morpheus/William decision. |

No other open campaign is usable for a TikTok-only plan (see below).

## Not usable / locked / avoid

- **Beast Games Season 3 Trailer - US** (MrBeast): open, 4d left, 6% paid, $0.70 per 1K. **Instagram Reels and feed only**; the dialog has no TikTok or Shorts section. Min 10 s (Reels only). Collab and stories not allowed. Required #BeastGamesSeason3 #mrbeastpartner; mandatory caption "Beast Games: World Champions—launches on December 16, 2026, on Prime Video". Rate is below the $1.00/1K authorization floor. Not usable for TikTok.
- **Beast Games Season 3 Trailer** (MrBeast, global): **now locked for submissions**, 4d left, 87% paid (was 5d, 67%). Its dialog lists TikTok, Shorts and Reels, but it cannot take new posts. $0.70 per 1K, below the floor. Avoid.
- **Drive Around Earth In Lamborghini, Keep It!** (MrBeast): locked for submissions, 5d left (was 6d), 100% paid, $1.00 CPM, 15 s min (from prior read), collab not allowed. Avoid.
- **Marco Penge x APN**: not on the open list this run (last run: 1h left, 0% paid). Status unverified.
- **Guess the Mystery Man 4**: not on the open list this run (last run: locked, 100% paid). Status unverified.
- **Guess the Mystery Man 3**: not on the open list. Status unverified.

## Joined campaigns (My campaigns, read this run)
- **The Drop: TikTok Edits**: submissions closed, 0m left, 4% paid, $0 earned. Unchanged.
- **The Lowdown: TikTok Edits (FX)**: submissions closed, 0m left, 3% paid, $0 earned. Unchanged. FX licensed footage still conflicts with the no-licensed-footage rule.
- **CODM LIVESTREAM**: submissions closed, 0m left, 100% paid, $0 earned. Unchanged.
- No joined campaign is open. No change in days left, percent paid, or rules.

## Vyro-wide notice (needs William)
- Banner: Creator Terms & Conditions updated, effective **November 23, 2026**. Still unacknowledged. Not clicked. Updated terms not read this run.

## Flags for Morpheus (decisions for William, not decided here)
1. **All's Fair S2 FINALE** is the only open campaign with TikTok accepted, but its footage is licensed Disney/Hulu TV content. That conflicts with PLAN.md's rule. Needs William's decision before any join.
2. **No TikTok-eligible open campaign is at a rate that meets the $1.00/1K floor other than All's Fair.** Beast Games US is Instagram only; Beast Games global is locked.
3. **Creator Terms** update (effective 11/23) still needs William's review and Acknowledge.
4. **Automation wording (unchanged):** Vyro's rules ban "automated posting" but do not name scheduling tools. See PLAN.md.

## Ending within 3 days or over 80% paid
- Ends within 3 days (open): none. Closest: Beast Games US at 4d.
- Over 80% paid (open): none. Beast Games global is at 87% but locked.
- Locked and over 80%: Beast Games global (87%), Drive Around Earth (100%).
- Joined and ending within 3 days: none.

## What changed since the last report (2026-12-06)
- **All's Fair Season 2 - FINALE**: 13d → 12d left; paid 3% → 11%. Rate and rules unchanged.
- **Beast Games Season 3 Trailer - US**: 5d → 4d left; paid 6% (unchanged). Rate and rules unchanged.
- **Beast Games Season 3 Trailer (global)**: 5d → 4d left; paid 67% → 87%; **now locked for submissions**.
- **Drive Around Earth In Lamborghini, Keep It!**: 6d → 5d left. Still 100%, still locked.
- **Marco Penge x APN** and **Guess the Mystery Man 4**: still off the open list. Status unverified.
- **Joined campaigns**: no changes.
- **Terms banner**: still Nov 23 and unacknowledged.
- **NEW campaigns**: none.

## Method and scan limits
- One dedicated tab (targetId 975C476744C2B2472F253F219570BFF9). The text action read the list only, so each dialog was read with `[role=dialog]` innerText after expanding "Show more". Cards were located by exact title text and clicked by page evaluate.
- One mis-click: a title match opened "I recreated Hunger Games in real life" (dialog only, nothing clicked inside). It was closed, then Drive Around was opened by exact leaf-text match.
- Footage links (f.io) were not opened, so durations and content are unverified.
- Platforms shown from the "TikTok/YouTube/Instagram content" sections of each dialog; the Platforms field itself renders blank in the text read.
- Vyro clipper-terms page and the updated Creator Terms were not read.
- Percentages and time-left values move between runs. Re-check before relying on any of them.
