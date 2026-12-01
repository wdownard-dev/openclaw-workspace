# REPORT: Baba Yaga picture library, one round (NOT LOCKED)

**Spend: $3.0426** from `SPEND.csv` (68 model calls, all ok; cap $4.00, estimate $3.04 incl. 20% re-roll). No STOP file.

| Step | Calls | Spend |
|---|---|---|
| A test: Baba Yaga turnaround with Odysseus style ref (copied Odysseus, dropped) + text-only re-run (accepted) | 2 | $0.086 |
| Masters and cards: 3 FULL turnarounds, 4 faces, 15 SIMPLE cards, 7 place masters, 5 prop masters | 34 | $1.384 |
| Derived: `baba_yaga_mortar`, `doll_lit`, `candle_snuffed`, 25 place variants (23 first pass + `weaving_day` and `montage` from the headroom) | 28 | $1.413 |
| Re-rolls: `skull_lamp`, `skull_gate` (hero figure leaked in), `baba_yaga` face x2 | 4 | $0.160 |

Over the $2.52 base estimate mainly because gen calls cost $0.035-0.065 each (edits with refs about $0.05). No FULL upgrades (`stepsister_b`, `girl_tale2`) were needed or bought.

**Deliverables.** 27 card ids (4 FULL, 15 SIMPLE, 2 derived characters, 5 prop masters, 1 derived prop) with composed cards in `refs/<id>__card.png`; 7 place masters, 25 variants, 5 free crops; `CONTACT-CHARACTERS.jpg`, `CONTACT-PLACES.jpg`, `CAST-CHECK.md` (0 MISSING), `cards.json` plus `cards_beat_overrides.json` (rule 21 beat ranges for `baba_yaga*`, `doll*`, `candle*`), `edge_checks.json`, `AUDIT-LOCK.md`. No `LOCKED.md`.

**Look at first.**
1. Baba Yaga card (`refs/baba_yaga__card.png`): nose (beak-like head-on), bone leg, face crop (low-res, `pose_snarl.png` is the sharp snarl).
2. `props/skull_lamp/prop.png` ember sockets; fence skulls cold white in `hut_clearing_night_lit` / `_night_gate_open`.
3. Three riders in a dark crop: `review/riders_dark.jpg`; Black Rider is the hardest night plate.
4. The two sisters side by side (CONTACT-CHARACTERS).
5. `hut_clearing_night_lit` and `_night_gate_open` (edge corr 0.65 / 0.55, visually consistent).

**Not meeting an identity line / deviations.** Style reference test failed (copied Odysseus), so no reference used anywhere. Stepmother dress is wine-plum rather than clear aubergine. Fence skulls and riders are painted in a richer style than the stick-figure characters (riders keep the cream background so they composite). The skull on `best_room` was left as generated.

**Script patches (logged):** five shot lines (B-005, B-015, B-089, B-114, B-126) changed per the colour rule; backup `library/SCRIPT-B-draft2.prepatch.bak`.

**Open questions.** Accept nose and stepmother shade as is? Re-roll the Baba Yaga close-up at full-res (about $0.05) if the crop is too soft? Hut interior dark/cold was kept per decision 2.
