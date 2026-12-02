# Vyro campaign scout report

Run: 2026-12-02, ~7:30 AM ET, by Scout (subagent run for Morpheus). Source: signed-in app.vyro.com session (default `openclaw` profile), one dedicated tab (targetId 543C44FCCD1D1FDB85EF697E75EF33CD). Read-only: the open list was scrolled to the end (no Load more control), every visible campaign dialog was read (campaign details via the dialog text), the Pay-rate sort was checked for a second copy of the list, and the My campaigns page was read. Nothing joined, submitted, acknowledged, typed, or changed.

## Ranked: open campaigns (not joined)

Only one campaign is open for submissions. The other three open-list cards are locked (see avoid list).

| # | Campaign | Ends | Paid | Rate/1M | Min len | Joined | Collab | Footage | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Marco Penge x APN (APN, golf creator story) | **3d (warning)** | 4% | $1.05 | not shown in dialog (unverified) | no | allowed | Two YouTube videos as source assets (f.io/1SMaRs-b, not opened) | Only joinable campaign. Clean rights, weak niche fit (golf/supplement). YouTube $350 of $350 available, Instagram $660 of $700 available. Shorts and Reels only, no carousels. Caption must mention Marco Penge and APN, no unsupported product claims. Stories banned. 5,000 views per post to be eligible, $1,000 per-post cap |

## Avoid / not joinable right now

- **Guess the Mystery Man 4**: locked for submissions, 100% paid, $1,750/1M, Ends 3d. Locked for new posts.
- **Guess the Mystery Man 3**: locked for submissions, 100% paid, $1,750/1M, Ends 2d. Locked for new posts.
- **Drive Around Earth In Lamborghini, Keep It! (MrBeast)**: locked for submissions, 100% paid, $1,000/1M, Ends 10d. Locked for new posts. Requires #mrbeast and #mrbeastpartner, 15 s minimum, collabs and stories banned.
- Mystery Man campaigns use Captain X clickbait with a required "Don't name the figure" rule and an on-screen question. Mystery Man 4 and 3 require footage from the supplied content folders, with no AI and no outside footage.

## Joined campaigns (My campaigns page, read this run)
- **The Drop: TikTok Edits**: submissions closed, 0m left, 4% paid, $0 earned, 0 submissions. Unchanged from 12-01 (4%).
- **The Lowdown: TikTok Edits (FX)**: submissions closed, 0m left, 3% paid, $0 earned, 1 submission, 0 pending. Unchanged from 12-01 (3%). FX licensed footage (licensed-movie rule conflict, flagged earlier).
- **Meet Vyro**: submissions closed, 0m left, 1% paid, $0 earned. Unchanged from 12-01 (1%).
- **CODM LIVESTREAM**: submissions closed, 0m left, 100% paid, $0 earned. Unchanged.
- **Family Guy - Halloween Special**, completed, 2 posts, 622 views, $0 earned.
- **Total Drama Roblox: Sinjin**, completed, 1 post, 12 views, $0 earned.
- **Call of Duty: Modern Warfare 4 (MrBeast DMZ)**, completed, 3 posts, 81 views, $0 earned.

The page header counts Live 4 and Past 3, matching the last run.

## Vyro-wide notice (needs William)
- Banner: Creator Terms & Conditions updated, effective **November 23, 2026**. Still not acknowledged. Not clicked. The updated terms were not read this run.

## Flags for Morpheus (decisions for William, not decided here)
1. **Marco Penge x APN ends in 3d** and is at 4% paid. It is the only joinable campaign. Joining needs William's explicit written Accept per JOIN-PROCEDURE.md.
2. **Creator Terms** update (effective 11/23) needs William's review and Acknowledge.
3. **The Lowdown** is closed at 3% paid. Its FX licensed footage still conflicts with the no-licensed-footage rule.
4. **Automation wording (unchanged):** Vyro's rules ban "automated posting" but do not name scheduling tools. See PLAN.md.

## Ending within 3 days or over 80% paid
- Ends within 3 days (open and joinable): **Marco Penge x APN (3d)**.
- Over 80% paid: Guess the Mystery Man 4 (100%), Guess the Mystery Man 3 (100%), Drive Around Earth In Lamborghini (100%). All locked. None joinable.
- Joined and ending within 3 days: none. Every joined campaign is closed.

## What changed since the last report (2026-12-01)
- **Marco Penge x APN**: ends 4d → 3d, paid 3% → 4%, Instagram budget $670 of $700 → $660 of $700 available. Now under the 3-day warning.
- **Behemoth! Movie Phase 4 (Disney)**: no longer in the open list. Not in My campaigns. Closed or removed, unverified.
- **Guess the Mystery Man 4, 3, and Drive Around Earth In Lamborghini**: now shown as locked for submissions at 100% paid. Last run they were card-only. Dialog "Ends" values this run: 3d, 2d, and 10d. Last run's card-based values (1d, 3d, 3d) are not comparable, because the card's "Xd ago" is post age, not time left.
- **Guess the Mystery Man (7d)**: no longer in the open list. Unverified whether it closed or moved.
- **Joined**: no changes. All four live entries are closed and percentages are unchanged.
- **Terms banner**: still Nov 23 and unacknowledged.
- **No new campaigns.** Four open-list cards in total.

## Method and scan limits
- One dedicated tab (targetId 543C44FCCD1D1FDB85EF697E75EF33CD). The open list was scrolled to its end in the inner scroller, not the window. The Pay-rate sort showed the same four campaigns (8 matches = desktop and mobile copies).
- Dialogs were read with `evaluate` on `[role=dialog]`, matching each dialog's title. Locked campaigns were readable this way and nothing was clicked besides opening their dialogs.
- The APN minimum video length is not in the dialog (unverified). Footage links (f.io) not opened, so durations and content are unverified.
- Vyro clipper-terms page and the updated Creator Terms were not read.
- Percentages and time-left values move between runs. Re-check before relying on any of them.
