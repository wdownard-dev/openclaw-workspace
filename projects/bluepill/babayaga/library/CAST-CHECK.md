# CAST-CHECK (Baba Yaga)
Beats with a state line read: 129 from `babayaga/SCRIPT-B-draft2.md` (`state:` and `shot:` lines). **MISSING: 0**

## State name -> card id (cards.json)

| state name | card id | uses |
|---|---|---|
| Baba Yaga | `baba_yaga` | 32 |
| Baba Yaga arriving | `baba_yaga_mortar` | 1 |
| Baba Yaga arriving in the mortar | `baba_yaga_mortar` | 2 |
| Baba Yaga asleep on the stove | `baba_yaga` | 2 |
| Baba Yaga at the gate in the mortar | `baba_yaga_mortar` | 1 |
| Baba Yaga at the loom | `baba_yaga` | 1 |
| Baba Yaga at the table | `baba_yaga` | 1 |
| Baba Yaga at the window | `baba_yaga` | 1 |
| Baba Yaga driving in | `baba_yaga_mortar` | 1 |
| Baba Yaga in the hut doorway | `baba_yaga` | 1 |
| Baba Yaga in the mortar leaving | `baba_yaga_mortar` | 1 |
| Baba Yaga in the yard | `baba_yaga` | 1 |
| Baba Yaga inside | `baba_yaga` | 2 |
| Baba Yaga leaving | `baba_yaga` | 1 |
| Baba Yaga on the stove | `baba_yaga` | 3 |
| Baba Yaga standing | `baba_yaga` | 1 |
| Baba Yaga stepping out | `baba_yaga` | 1 |
| Birch | `birch` | 2 |
| Birch stand aside | `birch` | 1 |
| Black Rider | `black_rider` | 4 |
| Black Rider fading | `black_rider` | 1 |
| Cat | `cat` | 4 |
| Cat at the loom | `cat` | 1 |
| Girl of tale 2 | `girl_tale2` | 7 |
| Girl of tale 2 at the door | `girl_tale2` | 1 |
| Girl of tale 2 at the loom | `girl_tale2` | 1 |
| Girl of tale 2 running; two dogs | `girl_tale2` | 1 |
| Real aunt | `real_aunt` | 2 |
| Red Rider | `red_rider` | 5 |
| Servant maid | `servant_maid` | 3 |
| Servant maid in the yard | `servant_maid` | 1 |
| Stepmother | `stepmother` | 10 |
| Stepmother at the house door | `stepmother` | 1 |
| Stepmother in the doorway | `stepmother` | 1 |
| Stepmother of tale 2 | `stepmother_tale2` | 1 |
| Stepsister A | `stepsister_a` | 12 |
| Stepsister A and Stepsister B now ash | `stepsister_a` | 1 |
| Stepsister A in the doorway | `stepsister_a` | 1 |
| Stepsister B | `stepsister_b` | 9 |
| Stepsister B as silhouettes | `stepsister_b` | 1 |
| The Gate | `tale2_gate` | 3 |
| Vasilisa | `vasilisa` | 63 |
| Vasilisa at the gate | `vasilisa` | 1 |
| Vasilisa in the doorway | `vasilisa` | 1 |
| Vasilisa on the step outside; Stepsister A and Stepsister B inside | `vasilisa` | 1 |
| Vasilisa outside | `vasilisa` | 1 |
| Vasilisa outside the gate | `vasilisa` | 1 |
| Vasilisa running to the gate | `vasilisa` | 1 |
| Vasilisa small on the road | `vasilisa` | 1 |
| Vasilisa standing | `vasilisa` | 2 |
| Vasilisa walking in | `vasilisa` | 1 |
| Vasilisa watching from the window | `vasilisa` | 3 |
| Vasilisa watching through the window | `vasilisa` | 1 |
| Vasilisa with the skull lamp | `vasilisa` | 7 |
| Vasilisa's mother | `vasilisas_mother` | 4 |
| White Rider | `white_rider` | 5 |
| the Hands (three pairs) | `hands_three_pairs` | 3 |
| the doll | `doll` | 6 |
| the doll in her hands | `doll` | 1 |
| the doll in her pocket | `doll` | 1 |
| the doll on the step | `doll` | 1 |
| two dogs | `dogs_pair` | 2 |
| two dogs; the Birch behind | `dogs_pair` | 1 |

## Prompt-text figures (no card, by design)

| state name | note | uses |
|---|---|---|
| as silhouettes against the glare | silhouettes/ash (no card) | 1 |
| at the edge | no figure / scale text | 1 |
| small | no figure / scale text | 2 |
| unseen | no figure / scale text | 1 |

## Location -> place id

| state location | place id(s) | uses |
|---|---|---|
| Baba Yaga's hut interior | `hut_interior (+loom_day for tale 2)` | 4 |
| Baba Yaga's hut interior and window | `hut_interior (+loom_day for tale 2)` | 1 |
| Baba Yaga's hut interior and yard | `hut_interior (+loom_day for tale 2)` | 1 |
| Baba Yaga's yard | `aunt_yard` | 2 |
| Baba Yaga's yard approach | `aunt_yard_approach` | 2 |
| Baba Yaga's yard, near the bath house | `aunt_yard_bath` | 1 |
| Stepmother's house exterior | `house_ext (+door_step, _dusk, _morning, _day variants)` | 1 |
| Stepmother's house exterior at the door | `house_ext (+door_step, _dusk, _morning, _day variants)` | 4 |
| Stepmother's house exterior at the gate | `house_ext (+door_step, _dusk, _morning, _day variants)` | 3 |
| Stepmother's house exterior, yard | `house_ext (+door_step, _dusk, _morning, _day variants)` | 1 |
| Stepmother's house, doorway | `house_room (+_dark)` | 1 |
| Stepmother's house, interior room | `house_room (+_dark)` | 12 |
| Stepmother's house, interior room and doorway | `house_room (+_dark)` | 1 |
| Stepmother's house, kitchen | `house_room_kitchen_day` | 1 |
| Vasilisa's mother's deathbed room | `house_room_deathbed` | 4 |
| a study | `study_desk / house_room_weaving_day` | 2 |
| an old woman's house in town, then a king's palace room | `study_desk / house_room_weaving_day` | 1 |
| clearing outside the hut | `hut_clearing (+variants)` | 16 |
| composite plate (not a place) | `COMPOSITE (cards on a place master)` | 1 |
| forest edge by the house | `house_forest_edge` | 2 |
| forest road | `forest_road (+variants)` | 7 |
| forest road to the clearing | `forest_road (+variants)` | 1 |
| hut interior | `hut_interior (+loom_day for tale 2)` | 27 |
| hut interior and the dark behind it | `hut_interior (+loom_day for tale 2)` | 2 |
| hut interior, corner | `hut_corner` | 2 |
| inside the fence by the open gate | `hut_clearing (+variants)` | 3 |
| inside the fence in front of the hut | `hut_clearing (+variants)` | 1 |
| inside the fence outside the hut | `hut_clearing (+variants)` | 6 |
| real aunt's house | `house_room_aunt_day` | 2 |
| same as B-012 | `(carried from earlier beat)` | 1 |
| same as B-057 | `(carried from earlier beat)` | 1 |
| same as B-058 | `(carried from earlier beat)` | 1 |
| same as B-073 | `(carried from earlier beat)` | 1 |
| same as B-094 | `(carried from earlier beat)` | 1 |
| same as B-128 | `(carried from earlier beat)` | 1 |
| stepmother's house, best room (interior) | `best_room` | 6 |
| stepmother's house, best room (interior), doorway | `best_room` | 1 |
| storehouse | `hut_interior_storehouse` | 1 |
| storehouse and hut interior | `hut_interior_storehouse` | 1 |
| tale 2 house | `house_room_tale2_day` | 1 |
| tale 2 house exterior | `house_ext_tale2_dusk` | 1 |

## Rule 21 beat overrides (cards_beat_overrides.json)
- `baba_yaga*`: `baba_yaga_mortar` on B-033-038, B-048, B-051, B-119; `baba_yaga` elsewhere (per WARDROBE 4.1).
- `doll*`: `doll_lit` on B-021-023, B-045-057; `doll` otherwise.
- `candle*`: `candle` B-004-007, `candle_snuffed` from B-008.
- Other prop cards (`skull_lamp`, `skull_gate`, `mortar_pestle_broom`, `gifts_set`) come from shot text; place variants per WARDROBE 4.2.
