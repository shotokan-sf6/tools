# TODO

Ideas and planned work for SHOTOKAN (the replay-review tooling and skills). Newest additions at the top of each section.

## Analysis depth
- [ ] **Faster batch capture: play replays at 8x speed** (Sean, 2026-11-30). Each replay takes about 2 minutes to record at 1x. Test whether REFramework can speed up replay playback (game speed or the replay's time scale) without the capture dropping or merging frames. The capture logs every frame, so a sped-up run needs per-frame hooks that still fire on every simulated frame. OBS video would also play at 8x, so a fast run would likely be capture-only (`--no-obs`).
- [x] **Mai's flame stocks (Homura)** (done 2026-12-01). No readable stock counter exists in the game objects (probed with work/stock_probe.lua), so `tools/mai_stocks.py` derives the stocks from action IDs: SA1 (1200/1204) sets 5 on hit or whiff (not on block or when punished), each powered special (own action IDs) costs 1, reset each round. The analyzer tags powered steps "(Homura)" in combo routes and stores `combo_routes.stocks_before`; libraries carry `stocks` per route and the lethal check requires them.
- [ ] **Revisit the 30-frame window for "first action after blocking / on wake-up"** (Sean, 2026-11-30, undecided). The analyzer's timings count any attack in the 30 frames after blockstun or wake-up as "attacked first" (set_stats `after_block_attack` / `wake_up_attack`; the site's "Attacks first after blocking" tile and the Quick read's "N of M first actions were attacks"), so a press 20+ frames late counts the same as a mash on frame 0; the frame 0-1 presses are only the separate `after_block_attack_f0` count. Decide how to split or narrow it (e.g. a within-2f number), then backfill.
- [ ] **Button sequencing:** define it, with Cammy-specific examples (Sean to explain the concept).
- [ ] **Structured gameplay:** better definition of offensive structure, and analysis of it in reviews (defaults, checkpoints, what follows each initiator).
- [ ] **Matchup-specific punishes:** (2026-12-10: punish windows now follow a move into its landing, so blocked DPs punished on the landing count; per-matchup reach is still open) know what is and isn't punishable per matchup (e.g. Cammy can't always punish Blanka Ball), so reviews don't flag a "missed punish" that wasn't there.
- [x] **Missed whiff punishes:** find whiff-punish openings that went unused (done: `shared_core_whiffs.py`, 15+ frame windows, reach from the box libraries where both characters have one). Still open: simulate other buttons to see which would have counter-hit.

## Reports
- [ ] Convert the reports written before 2026-12-10 (one-off scripts in work\) to specs in the modular formats (`shotokan-report` skill), each when it's next revised, so `report rebuild` keeps them current after data fixes.
- [ ] Data sections still missing for the formats: decision presses by range, punish windows, hits by victim state, combo routes and lethals per player (today pulled by hand into the text).

## Review tiers
- [ ] **sf6-coach-shog in Quick reviews?** Since the tier split (2026-11-24) it loads only in full-review-report. Try a few Quick reviews with and without it and decide whether some of its rules (2MK confirms, wake-up options, taking throws, risk vs skill gap) should move into quick-review-report.
- [ ] Which other parts of a review benefit from hand-written notes and which can be generated (Sean's open question, 2026-11-18); move work between the tiers accordingly.

## Beyond the guideline skills
- [ ] Look past the skills set by Sean or built from YouTube guides. Once sequence / structure analysis works better, track meta ideas long term: game plans, offensive structure and the sequences players use.

## Long-term tracking and prediction
- [x] Store long-term data for both players in every reviewed set (the reviewed player and the opponent). Every reviewed set is ingested, whoever it's for.
- [ ] Export trends to character-specific data (a store or skill) and by MR range, to compare what works at different levels of competition. *(2026-11-26: the MR-range half is the site's Stats by MR page; character-specific notes started with the A.K.I. section of sf6-character-notes.)*
- [ ] Score the advice: when review notes highlight something as a strength for the set winner, bump that advice's points; when they highlight something as a weakness for the set loser, bump that too.
- [ ] Make matchups predictive before review from this data: "Cammy wins if..." per character matchup, and per player profile type (archetype and spectra).

## Pro replays
- [ ] Review pro vs pro replays and track them the same way long term.
- [ ] Test whether player traits plus the character matchup can predict pro match results.

## Already noted
- [x] Fixed 2026-12-10: ingest erased sets.opp_mr_start on non-ranked sets (re-ingest of 2026-12-09); `mr_changes` now fills it for every set, migration 0002 refilled it, bands recounted. Was: `mr_band_gaps.py` recount came out wrong on 2026-12-10 (≤1600: 18 players / 2 decided low-vs-low sets, against 179 / 87 on 2026-12-09), likely band or player counting after the metrics-registry change; fix, then recount the bands (close punish rates changed with obs-0068).
- [ ] Predictions: start from the MR gap and grade each key factor as data (as of 2026-11-26 blind winner picks are 74% of 182 sets, against 67% for the higher-MR player where both MRs are known; Low-confidence picks 61%).
- [ ] Name the internal moves still shown as IDs for Zangief, Marisa, Ingrid and Yasmine; confirm Arjun's Divine Pillar (`03`) and Cruel Shoulder (`623P`) names. (Done 2026-11-26 from the wiki and capture inputs: A.K.I., Jamie, Alex, Elena.)
- [ ] Measure conditioning: how players condition each other over a set.
- [ ] Respect `sets.excluded` (1v1me betting matches) in the other tools that read the sets table: quick_review_reads, character_baselines, full_review_fireball_drive_rush, sf6db_export (spectra_calibrate done; checked 2026-12-10). `shared_core_db.py history` and SHOTOKAN Web's publish already leave excluded sets out (2026-11-26).
- [ ] Winner weighting for the Economy of Buttons.
- [ ] Correct the hand-written burnout counts in older review docs (cadii, Grozznuy) for the lethal-burnout rule (and since 2026-11-30 the end-of-game and killing-super recount, obs-0047).
- [ ] Lethal check: add Critical Art routes (needs the attacker's life before the combo stored in `combo_routes`), and recheck route damage per starter scaling once more sets exist (many routes are still `likely`, seen once per starter type).
- [ ] Combo routes: steps still show raw move codes (2026-12-10: 111 routes with Mai "8PP"; 69 hit starters with raw codes such as `_600`, `5360_DRD_CL_ST`); name them in the analyzer's tables.
- [ ] Stick-figure viewer: character looks for characters beyond Cammy and Akuma.
