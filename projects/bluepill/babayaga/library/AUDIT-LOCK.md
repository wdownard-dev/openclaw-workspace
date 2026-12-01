# AUDIT-LOCK: Baba Yaga picture library audit (images reviewed on contact sheets and targeted crops; NOT LOCKED, William locks after review)

| Check | Result | Note |
|---|---|---|
| A1 Baba Yaga bone leg + hooked nose on every Baba Yaga image | PASS | turnaround (both views), `face.png` (crop of the snarl pose, iron teeth), `pose_snarl.png`, `baba_yaga_mortar` (nose, hair, shawl; bone leg hidden in the mortar by design) |
| A2 Nose reads as hook, not beak | MINOR | in the front view the nose points straight down like a beak; the three-quarter view hooks. Fallback per risk 1: plain hooked nose in profile only. William to judge |
| A3 Baba Yaga face close-up | MINOR | `face.png` is a crop of the second re-roll (smooth stick-style face, dot eyes, iron teeth), low-res (1140x960 from a 380x320 crop). The first close-up (`face_v1_NOTUSED.png`) is a sharper but wrinkled, warty, off-style face: NOT USED |
| B1 Two sisters read as two | PASS | A short, round, two side buns, mustard blouse, pillow with pins; B tall, thin, one topknot, teal dress, needles + grey stocking. `stepsister_b` stays SIMPLE (no upgrade needed) |
| B2 Stepmother vs sisters vs Vasilisa silhouettes | PASS | wide + covered head / short + buns / tall + topknot / small + kerchief + braid |
| C1 Three riders separable in a dark crop | PASS | `review/riders_dark.jpg` (cards keyed onto night blue): White shows streaming cloak and bare head, Red shows the tall tasselled cap, Black shows hood and heavy cloak with a thin brown rim. Black on a pure night plate remains the hardest plate (risk 3); the one pale horse eye is faint, plate prompt should add a cold rim light |
| C2 Colour rule: only riders in white / red / black | PASS with notes | pixel scan of every non-rider character card: 0% pure white; red-ish pixels only in the rust-brown skirt of stepsister A (2.7%), the aunt's cheeks (1.7%) and the doll's rust hem (1.2%), none pure red; black only in outlines and the maid's/cat's dark shades (<=5.6%). Stepmother dress averages RGB (99,46,59): a dark wine-plum, reads aubergine, leans toward red in dim light (William to eyeball) |
| D1 Skull glow: fence skulls cold white, never orange | PASS | `hut_clearing_night_lit` and `_night_gate_open`: all fence skulls cold blue-white. `_dawn_gate_open` shows low-sun orange on the fence from the sunrise, skulls themselves dark |
| D2 Skull lamp is the only orange skull | PASS | `skull_lamp` ember sockets; `best_room` skull ember sockets |
| E1 Hut gate states | PASS | master/night_dark/dawn/morning/night_lit gate SHUT; `night_gate_open` and `dawn_gate_open` gate swung wide; same hut, fence, legs and tree in every variant (edge corr 0.55-0.84) |
| E2 Doll / candle states | PASS | `doll` eyes plain dots, `doll_lit` both eyes ember orange, rest identical; `candle` lit with steady flame, `candle_snuffed` no flame and a smoke curl |
| F1 Variants match masters | PASS | all 25 place edits keep geometry. Lowest edge correlations: `hut_clearing_night_gate_open` 0.549 (below 0.6 but visually the same scene, gate and hut where they should be: accepted), `house_ext_morning` 0.583 (accepted by eye). Character/prop edits (`doll_lit` 0.16, `candle_snuffed` 0.17, `baba_yaga_mortar` ~0) score low because the images are mostly blank cream or intentionally recomposed; checked by eye |
| F2 Crops | PASS | `house_forest_edge` re-cut (0.2-1.0 of master width) after the first crop cut the house to a sliver |
| G Non-canonical images | NOT USED | `characters/baba_yaga/face_v1_NOTUSED.png`; the Odysseus-referenced Baba Yaga test (overwritten; the model copied Odysseus, reference dropped); `review/_style_ref_NOTUSED.png` |
| H Skull props | PASS after re-roll | first `skull_lamp` and `skull_gate` masters contained an Odysseus-style hero figure (the style block's hero text leaks); re-rolled with no style block and "no figure", clean |
| I Ash mounds (`best_room_ash_morning`) | MINOR | grey morning light and dim skull are right; the three ash mounds are small and hard to see at contact-sheet size. The plate prompt can add them |
| J Hands | PASS | exactly six hands, three pairs, in one row; small in frame, enlarge in plates |

## Contradictions and blockers

| ID | Severity | What | Status |
|---|---|---|---|
| (none) | blocker | no blockers remain | |
| M1 | minor | nose reads beak-like in the front view (A2) | open, William's call |
| M2 | minor | stepmother dress leans wine-red (C2) | open, William's call |
| M3 | minor | Baba Yaga face close-up is a low-res crop (A3) | open |
| M4 | minor | ash mounds faint (I) | open |
| S1 | script patch | five shot lines patched to the colour rule per WARDROBE 1.4: B-005 "deep aubergine dress", B-015 (line 91) "tiny ochre dress", B-089 (line 469) "deeper ember orange", B-114 (line 598) "at a bend in the road", B-126 (line 660) "cream linen". Original saved as `library/SCRIPT-B-draft2.prepatch.bak` | DONE, logged |
