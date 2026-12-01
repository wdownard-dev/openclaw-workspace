# BRIEF-LIBRARY: Baba Yaga picture library, one round (images; real spend, HARD CAP $4.00)

Worker: Sonnet (this run is the worker; do not spawn others). Context cap 100k: view contact sheets, never every image. No messages to anyone except your final reply. Do not read session history. Write only inside `projects/bluepill/babayaga/library/` (and `babayaga/SCRIPT-B-draft2.md` ONLY for shot-line patches the audit requires, logged). Never modify the Greek `projects/bluepill/library/` or `norse/library/` (read-only references).

## Read first (in this order)
1. `babayaga/library/WARDROBE.md` INCLUDING the last section "WILLIAM'S DECISIONS" (binding; resolves all 7 open questions as the recommended options).
2. `PROCESS.md` Stage 3 (simplified card spec) and rules 1-29, esp. 3, 5, 6, 21, 26 (content filter: keep violence stylised; two-step builds).
3. `library/characters/odysseus/CHARACTER.md`, `video2/tests/stickfig/prompts/STYLE.txt` (style block appended to every prompt), `library/AUDIT-LOCK.md`.
4. `norse/BRIEF-LIBRARY.md` (the precedent brief: follow its steps A-F) and `norse/library/` tooling: copy `gen.py`, `common.py`, compose/derive/cast_check/edge-check scripts into `babayaga/library/`, adapt names. Set `CAP = 4.00`. `OPENAI_API_KEY` is in the environment. On a STOP file or the cap, stop and report.

## Method
Same as the Norse brief, with these differences:
- Cards and places come from `babayaga/library/WARDROBE.md` sections 1-4 (27 card ids, 7 place masters, 25 place variants, 5 prop masters). Paste identity lines verbatim. Cost target $3.04 (63 images + 20% re-roll); cap $4.00.
- Step A test card: `baba_yaga` FULL turnaround (hooked nose, one bone leg, wild grey hair, umber shawl, iron pestle). Check at small size; one prompt adjustment and one re-run allowed; report what changed. Style-only Odysseus reference test as in Norse; drop it if the model copies his face or clothes.
- Derived cards (`baba_yaga_mortar`, `doll_lit`, `candle_snuffed`) and every place variant by EDIT from the master; crops are free (Pillow). Edge-correlation check on every derived edit (0.6-0.75 pass).
- Colour rule is a gate: only the three riders wear white, red or black. Audit that no other image has pure white/red/black clothing or props.
- Skipped to save money: `forest_road_montage`, `house_room_weaving_day`, `hut_clearing_dawn_gate_open` are NOT cut (William wants B-048 gate open), so keep the dawn gate-open variant; the other two only if the cap allows after everything else.
- Step E: `cast_check` against `babayaga/SCRIPT-B-draft2.md` `state:` and `shot:` lines -> `CAST-CHECK.md`, 0 MISSING, plus `cards.json` {state_name: card_id} per rule 21 (baba_yaga vs baba_yaga_mortar beat ranges are in WARDROBE).
- Step F: audit A-F to `AUDIT-LOCK.md` (bone leg and nose consistent on every Baba Yaga image, two sisters read as two, three riders separable in a dark crop, skull glow cold white never orange, hut gate states, doll/candle states, variants match masters). Mark non-canonical images NOT USED. At most ONE re-roll round, cap-aware.
- Do NOT write `LOCKED.md`. William locks after review.

## Review artefacts
`CONTACT-CHARACTERS.jpg`, `CONTACT-PLACES.jpg`, `REPORT.md` (spend by step vs estimate, re-rolls, anything not meeting an identity line, what William should look at first: Baba Yaga card (face, stove pose), skull lamp, three riders side by side in a dark crop, the two sisters, `hut_clearing_night_lit` and `_gate_open`).

## Final message (max 10 lines)
Files, counts of cards/places/variants, total spend from SPEND.csv, CAST-CHECK MISSING count, AUDIT blockers remaining, open questions.
