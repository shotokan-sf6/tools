# Changelog

Notable changes to the SHOTOKAN review tooling and skills, newest first. Every push adds its changes here.

## 2027-01-02 (Fireballs that hit a jumper, and jumps at your own fireball)
- Jump-ins: a jumper hit by the defender's own fireball has a result of its own, `fireball`, and is no longer an anti-air. No anti-air was needed, so these jumps are on neither side of `anti_air_pct` and `jump_in_stopped_pct` (nor among the busy ones): `jump_ins_by_fireball`, and `own_jumps_by_fireball_pct` for own jumps. Read from the projectile log's contact, not from the move label; a fireball that trades with the jump attack counts, a button that trades under a fireball stays a trade. Anti-air rates move: everyone -1.2 points, Ingrid -7.4, Dhalsim -3.6, Akuma -3.0, Guile -2.8; characters without a fireball not at all. (T-329)
- Jumps at a player's own fireball: `jump_ins.fireball_situation` (one fireball in neutral, a fireball trap, other), `fireball_move`, `fireball_left` (from being free of the throw, as seen, to the jump's usual arrival; 0 or fewer would take inhuman reaction time and is not a missed anti-air) and `fireball_hit`. Metrics `jump_fireball_n_* / _t_*`, `anti_air_fireball_n_pct / _t_pct`; a trap share needs 20 jumps, one fireball 10. A.K.I. has no trap numbers. Migration 0044. (T-329)
- `projectiles.block_adv` (the measured block advantage of each blocked fireball thrown from the ground; empty in burnout and when a super or a Drive Rush froze time on the way) and `next_delay` (frames before the next fireball); `fireball_trap_open_pct` / `_full_pct`: the share of blocked fireballs from which a trap is open, or leaves time for a whole DP input. (T-329)
- `cli.py jumps fireballs [--player CFN|NAME] [--char C] [--since DATE] [--ranked]` prints both by character; `jumps backfill` fills the new columns and counts all jump-in counters of a set again from its rows, and exits 1 when a set had to be left as it was. (T-329)

## 2027-01-01 (Coaching rule: notice, don't judge)
- `sf6-coach-shog`: "Notice, don't judge", from W. Timothy Gallwey's *The Inner Game of Tennis*. When a player is tilted or upset with themselves, bring their attention back to the current game and stay positive; describe instead of grading, one thing to notice per session, mechanics in training mode. With when it fits and when it doesn't.

## 2027-01-01 (Second prediction for comparison, and buffer the DP after a throw)
- A second blind prediction (MR plus head to head, character matchup and recent form) is stored beside the MR one for ranked sets, for a later comparison only. Nothing grades or shows it, and the current predictions do not change (T-331).
- Coaching rule: buffer the DP motion after every throw attempt and press the button on a jump, with the numbers behind it.

## 2027-01-01 (Review lists read labelled comments; DP during recovery)
- Review lists: labels in square brackets after the players' names in an IDs file are ignored. They made every game nameless, so games waited for other lists and sets were cut in two. `review-lists approve` refuses a list when it can't read most of its comments (`--unnamed` goes on), and the reason for a wait says when names are missing. (T-330)
- `sf6-coach-shog`: start the DP while your own button is still recovering, with how often each MR band does it. (T-330)

## 2027-01-01 (Late anti-airs, throws at a jump and time left)
- Jump-ins: an anti-air special whose button came 1 to 3 frames after the jump hit is its own answer, `late`, apart from "not ready"; a throw input (throw or tech) at the jump is `throw`, apart from "other button". `result`, `context`, `anti_air_pct` and the misinput share keep their meaning. (T-326)
- New `jump_ins` columns: `frames_left` (from being free of the defender's own normal or throw to the jump's usual arrival; zones no time / 1-6 / 7-14 / 15 or more; no time, 0 or fewer, would take inhuman reaction time and is not a missed anti-air) and `dp_input` (frames from the first direction of a 623 to its button). Migration 0043. (T-326)
- New metrics, the shares and the average with a minimum sample: `anti_air_late_pct`, `anti_air_threw_pct`, `jump_faced_nt / f1 / f7 / f15`, `anti_air_not_ready_f1 / f7 / f15_pct`, `dp_input_frames`. The late share is of the jumps where a late one can be read; the others have no value. (T-326)
- `cli.py jumps answers` shows late, throws, the zones, and the DP input time (median and average) with how many jumps left no time for a DP, time only when its motion begins during the recovery, or time for the whole input (8 frames, or the player's own average). (T-326)
- `sf6-coach-shog`: a late DP and a throw or tech beaten by a jump are their own cases; was there time for a DP (8 frames to input it, most players take about 10); jumps with no time left would take inhuman reaction time. (T-326)

## 2027-01-01 (What the defender did about a jump)
- Jump-ins say what the defender did about a jump they were free to anti-air: stopped, stopped by a button that was already out, parried, anti-air lost, misinput, another button, a button with no move, moved, or none of these ("not ready": they stood, crouched, blocked or walked back). New `jump_ins` columns `answer`, `answer_move`, `aa_special`; `result`, `context` and `anti_air_pct` keep their meaning. Migration 0042. (T-321)
- What counts as a misinput was read off the DPs that came out and checked against the same stick and button with no jump on screen, so a walk up into a kick is not one; a quarter circle that gives a special can't be read and is not one either. (T-321)
- `jump_ins.after_whiff`: a jump from neutral that came right after the defender's or the jumper's own whiffed normal (still out, or ended at most 30 frames before). (T-321)
- New metrics, each with a minimum sample: `anti_air_ready_pct`, `anti_air_worked_pct`, `anti_air_misinput_pct`, `anti_air_not_ready_<situation>_pct`. (T-321)
- `cli.py jumps backfill [--read]` fills the stored sets from their captures (resumable), `cli.py jumps answers` prints the split by MR band and by situation. (T-321)
- `shotokan.invuln.anti_air` / `anti_air_motions`: which specials are anti-airs, and their motion, from the invincibility notes in the frame data. (T-321)
- `sf6-coach-shog`: where the stored anti-air split is and how the MR bands compare; what to do about a jump during your own button, by frames left (under 7 / 7-14 / 15 or more); judging yourself by B and C game nights; practising the situation, not only the move. (T-321)
- `cli.py jumps answers --player`: the comparison groups leave that player out, and every group says how many players it has and the busiest one's share of its jumps. (T-327)

## 2026-12-31 (expectations for improvement)
- Coaching rules: set realistic expectations with every fix, plan or progress answer. Most concepts need a week or more of practice, a shift in focus can show right away, and progress often isn't linear. Name the step the player is on: identify, study, practise, or use it in sets with stakes.

## 2026-12-31 (anti-air wording)
- Coaching rules: the anti-air rule now separates "went for it and it went wrong" (a misinput, or the move lost) from "free to anti-air, but wasn't ready". For the second, name the situations where those jumps come, so the player knows when to look for them. Never tell a player they didn't try.

## 2026-12-31 (OD names and Drive cost, second part)
- E. Honda's follow-ups of OD Sumo Step always read (OD): Teppo Double Slap, Teppo Triple Slap and Taiho Cannon Lift. About half of them read as the plain move. Combo routes with them now show the 2 bars they cost (T-315).
- Zangief's OD Siberian Express reads (OD) when it comes out of another special or the second button comes a frame late. In all 1,351 games with either character no plain version became OD (T-315).
- When an OD move absorbs a hit with armor and then starts a combo, its Drive bars count for that combo. They stayed on the armor row, and the combo showed 0 (19 combos) (T-315, T-316).
- When a hit is cancelled into an OD move that gets absorbed and starts nothing, the hit has the bars, the same as when the OD move is blocked (T-315, T-316).
- Each Drive bar counts for one combo. Two combos close together could both have the same bar; now the one that spent it has it (T-315, T-316).
- E. Honda's combos that start with an OD Sumo Headbutt, Sumo Smash or Hundred-Hand Slap have the Drive of that move: 81 combos were too low, 76 of them at 0 (T-315, T-316).
- Coaching rules: split a low anti-air rate into how often the player tried something and how often it worked before giving advice. Trying more is most of the gap between 1400-1599 and 1800+ MR. The Drive efficiency skill says which combo each bar counts for (T-315).
- Move names and ordinary words that match a player's name (Devil, Cancel, Early, Element, Mirror, Silent, Snake) no longer stop the site update or get blanked in the site's manual (T-319).

## 2026-12-31 (Hit confirms on the site, and three optimization skills)
- The hit confirm metrics are public, so the site shows them: `confirm_cancel_*`, `confirm_drc_*`, `confirm_light_gap` and `confirm_link_gap`, each from 25 hits and 25 blocks. Late cancels and Drive Rush cancels at low Drive stay internal. Their base counters have clearer descriptions. (T-313)
- `sf6-coach-shog`: a "press window" term for links, the link's own frames plus 4 of input buffer. It makes a link easier to time, not easier to confirm. (T-313)
- Two new scripts: `optimize_combos.py` (what better combo routing is worth to a player) and `optimize_confirms.py` (what confirming more hits is worth), with `optimize_core.py` behind both. They read sf6.db only and print. They need numpy, now in `requirements.txt`. (T-317)
- Two new skills that explain how to read them: `coach-shog-optimization-combo-efficiency` and `coach-shog-optimization-confirm-efficiency`. (T-317)
- `optimize_combos.py improve`: a player's most common combos, and for each the best overall, most damage, best oki and most corner carry among routes that 1800+ and notable players use, with the reason. (T-318)
- `optimize_confirms.py bands`: what every confirmable starter is worth a round for a player, each MR band and the notables, and where the gap comes from. (T-318)
- New script `optimize_neutral.py` and skill `coach-shog-optimization-neutralskip-defense`: what anti-airing jump-ins, checking raw Drive Rush and stopping neutral skips is worth. (T-318)
- Combos after a perfect parry (half damage) are left out, and combos that start with the attacker's own back to the corner are kept apart from midscreen ones. (T-318)

## 2026-12-31 (Combo cost, OD names and hit confirms)
- A combo that starts with a super has the super bars it cost. The bars leave on the super's first frame, long before its first hit, so nearly all of these combos showed 0. Each super bar counts for one combo only. Sonic Breaks during Guile's SA2 still show 0: the install paid for them (T-310).
- The same for a combo that starts with an OD special that is slow or has to travel (fireballs, Gladius, Phalanx, traps): its 2 Drive bars count now. When the move first absorbs a hit with armor or is absorbed by it, the bars stay on that row and the combo after it still shows 0. Spending per round was right all along (T-310).
- `hits backfill --sets A,B` recounts only some sets, and `--sets` there and on `reanalyze` can read a file (`--sets @FILE`) (T-310).
- Hits and knockdowns from the later part of an OD special read (OD): Cannon Spike, Vertical Rolling, Sun Veil, Gou Hadoken, Scutum step, Air Slasher, most Siberian Express and others were stored under the plain name. A few OD Siberian Express and Teppo Double Slap hits still are (T-311). (T-310)
- New: hit confirm windows for every button. `cli.py confirm build` works out how many frames each cancelable button and each real link gives to see the hit, from our own captures and box libraries, into `frame_data\confirm_windows.json` and the table `confirm_windows`. Where the latest cancel seen is 1-2 frames under the formula the formula is used, 3 or more under it the seen one (the button closes early); both numbers and the reason are kept. Under 15 frames, and any cancelable 2MK, is marked as not reliably confirmable. Links also carry a press window: link leniency plus the 4 frame input buffer, measured in our captures (T-313).
- New: three hit confirm numbers per player, each from 25 hits and 25 blocks, never combined. Light strings and links: the share that commits on hit minus the share on block. Cancels: the two shares side by side, with Drive Rush cancels the same way beside them. DP-type moves without a block advantage of our own count as committing (a list by move id, `confirm.DP`). Buttons that hit more than once are left out, and what a player did next never decides whether a contact counts. Only games that mark every punish counter; anything started by a punish is left out (T-313).
- New ingest step `confirm`, `cli.py confirm backfill / build / rescore / windows / moves / show`, tables `confirm_obs` and `confirm_chances`, migration 0041 (T-313).
- The reading cache of the backfills (`turnsfill.code_sig`) no longer goes stale when `confirm build` writes its own file (T-313).
- The metrics registry has a new kind, `gap` (one rate minus another), and `min_n` (no value under that many, on both sides where a second one is named). The new metrics stay internal and out of the publish copy until the site can show them (T-313).
- GLOSSARY: hit confirm window, hit observation window, link leniency, input buffer, press window, hit confirm gap, hit share and block share, committing (T-313).

## 2026-12-31 (Coaching: which link after Cammy 5MP)
- Cammy notes: which link to use after 5MP, by the kind of hit. On a clean hit that isn't meaty, 5MP, 5LK or 5LP; on a counter hit or a meaty, 2MP, 5HP or 2MK.
- Hit confirm theory: check the choice of link before blaming the timing of a dropped one, with Cammy 5MP > 2MP as the example.
- Removed a duplicated line about meaty links from the Cammy notes.

## 2026-12-31 (Coaching: Drive Rush cancel confirms recounted without punishes)
- Hit confirm and Drive Rush cancel theories recounted on games from 4 December 2026, the first with every punish counter marked. Older games had let some punishes count as confirms. On hit the cancel is worth about +545 after counting Drive, on block about -191.
- Confirming beats always rushing at the calibrated bar value (2MP +177, 2MK +140, 5HP +104 a contact), but only breaks even if a Drive bar is worth as little as 262 damage. The earlier text said it won at either value.
- Added how to judge a confirm into a link, with Cammy 5MP as the example: links landed on hit against buttons pressed on block.

## 2026-12-31 (Coaching: hit confirming, Drive Rush cancel confirms, corner burnout)
- Two new theories in the coaching skill. Hit confirming: a cancel has to be in by the button's last active frame, a link waits for recovery, and the hit confirm window and the hit observation window are kept apart. A confirm window under 15f counts as not reliable to confirm; light strings are judged as a string.
- Confirmed against pressure Drive Rush cancels: what the cancel is worth on hit and on block, by the player's own Drive, and which buttons to confirm (2MP, 5HP) or buffer (2MK).
- New rule for burnout in the corner: Mai, Dee Jay, Elena and Zangief have no level 1 that answers a Drive Impact, so they need 2 super bars to be as safe as other characters with 1. In the data a Drive Impact stunned them 83% of the time at one bar, against 67% for characters whose level 1 works.

## 2026-12-31 (Oki: a shown habit is a nudge, not a full switch)
- Coaching rule for oki follow-ups changed: when the defender gives the same wake-up response 2 of the last 3 times, add the option that beats it to the mix instead of switching to it. Something else still happens about 75-90% of the time, and players repeat their last choice no more than a shuffle would. The counter becomes the main option only when the count over the whole set backs it up, or when the payoff is big.

## 2026-12-31 (Landed command grabs: real strength and Drive cost (T-309))
- Blanka's Wild Hunt that lands has the strength it was pressed with. The game gives the grab that connects one name at every strength, and that name was read as OD, so nearly every landed one was stored as (OD) (T-309).
- Cammy's Fatal Leg Twister out of a charged Hooligan reads (H), not (OD): the same cause, and it costs no Drive (T-309).
- The Drive an OD command grab costs is counted. The 2 bars are paid as the grab starts, long before its damage, so Screw Piledriver, Power Bomb, Oicho Throw, Embrace and others showed 0 Drive spent. A Drive Rush right before a throw or grab counts too, as it does for a strike. The Drive spent per round was right all along (T-309).

## 2026-12-30 (MR band coaching: full recount)
- MR band coaching skill recounted on 30 December (1,282 / 988 / 696 / 632 players at 1600 or below, 1601-1799, 1800+ and notables; 947 and 3,006 decided sets in the two winner splits). The priorities and their order stay the same.
- Whiff punishes now read 24 / 29 / 30 / 31% by band. Every character has a hitbox file since 30 December, so more whiffs count as missed chances: don't compare with earlier rates. Between two players at 1600 or below, the rate no longer separates the winner (51% of 567 sets).
- Anti-airs read 32 / 38 / 40 / 44% by band, and a steady rate goes with winning below 1800 too when those bands are taken together.
- A few figures were not recounted and keep their earlier date in the text, such as Drive Impact by situation.

## 2026-12-30 (Block and hit advantage without cancelled presses (T-307))
- Our own block advantage, hit advantage, total and recovery frames no longer count a button that was cancelled before it changed length: Blanka's 5HP measures -3 on block (it read -8), Ed's 5MK -5 (-9), Marisa's 5MP -1 (-3), Luke's 5HP -4, Juri's 5MK -4 (it read -8). One or two full presses are enough to keep a number when the move has the same length everywhere else; with none it says few samples, and Capcom's or the wiki's value is used where there is one (T-307).
- A move its player is hit out of before it ends still counts as a full sample when there are few others, such as a blocked reversal that is always punished (T-307).
- A number that changes, or that had too few samples before, is only published when the patch's own uncancelled presses show it; otherwise it says few samples (T-307).
- For moves whose cancelled buttons are now left out, a doubtful value that was held back on one patch is checked on the later ones too (T-307).

## 2026-12-30 (Button names by move id, hitboxes for every character, style ratings of renamed players)
- Buttons the game's own move list calls by a wrong direction have their right names, by move id: Guile's 3HK (was "4HK"), JP's 6MK and 6HK ("3MK", "4HK"), Rashid's and Ryu's 6HK ("3HK"), Dee Jay's 6MK ("3MK"), and Dhalsim's low kicks: the down-back ones are 1LK / 1MK / 1HK (were "2LK" / "2MK" / "2HK") and his slides 2LK / 2MK / 2HK (were "3LK" / "3MK" / "3HK"). They are judged with their own block advantage and startup now (T-306).
- Blanka's 5HP and 6HP have their right names. The game calls his 5HP "4HP" and his 6HP "5HP", so a blocked 6HP was judged as -3 (it is -15) and its missed punishes were left out, and 5HP was judged as -8 (it is -3) (T-305, T-306).
- Blanka's 6HP is timed as the 18-frame button it is: hits during its startup are counter hits, and it is no longer offered as a whiff punish it's too slow for. At -15 on block it doesn't count as a neutral poke any more (T-305, T-306).
- Hitbox files for nine more characters (Alex, Dee Jay, Dhalsim, Guile, Jamie, JP, Lily, Rashid, Zangief) and more of E. Honda, Marisa and seven others, so every character has one: whiffed long buttons now count as reachable while the limb is still out, and more whiffs count as a missed chance (T-306).
- C. Viper's hitboxes are under the right buttons (her 6MP was filed as 6HK), and games from before the 12.17 patch find the right hitbox of C. Viper, Ken and Yasmine, whose moves got new ids with it (T-306).
- A.K.I.'s 6HK and 6HP and Terry's 6HP count with their own reach in whiff punishes (T-306).
- A new hitbox or reach run names moves by id for every character, and a hitbox file says which patch its ids are from (T-305, T-306).
- `whiffs backfill --char A,B [--without C,D]` redoes the whiff step for the sets of some characters, and `reanalyze --char` takes a list (T-306).
- A long run on more than about 1,200 chosen sets starts again: the list went over what a Windows command line holds (T-306).
- Neutral drills walk the dummy back after Blanka's 5HP, which moves forward, and not after 6HP, which doesn't (T-305, T-306).
- A player who changed their name keeps all style spectra when an older set is read again: the behaviour counts, corner time, decision presses and pokes are matched by player ID, not by the current name (T-308).
- `spectra_backfill.py DB --renamed` fills the gaps in stored sets without reading captures again; scores of other players don't move (T-308).
- Hand-written reviews that carry a player's older name get their spectra and the reviewer's own scores again (T-308).

## 2026-12-29 (Move names (Ken's OD Tatsumaki, Quick Dash Dragonlash), missing denjin_charge.py, faster rescores and re-ingests)
- OD labels, the leftovers: the end of Cammy's Spiral Arrow and Cannon Spike and the landing of Reverse Edge, and the landing of Rashid's Spinning Mixer, no longer turn a plain use into (OD). JP's OD Amnesia and M. Bison's Head Press out of OD Shadow Rise read (OD) every time (T-294).
- Ken's Dragonlash Kick out of Quick Dash costs no Drive and is its own move now: Dragonlash Kick (Quick Dash). It read Dragonlash Kick (OD): 609 uses in 330 sets (T-294).
- Ken's OD Tatsumaki read Dragonlash Kick (OD); it reads Tatsumaki (OD) now: 265 uses in 234 games, 180 sets (T-294).
- Kimberly's plain Sprint right after an OD Sprint follow-up, and what comes out of it, no longer reads (OD): 84 Sprints in 48 games, 36 sets (T-294).
- Added the missing `denjin_charge.py` (Ryu's Denjin Charge). Without it the analyzer, the combo libraries and the lethal check stopped with "No module named 'denjin_charge'" in the copies from 2026-12-26 on (T-294, T-302).
- `punish rescore` and every re-ingest are much faster: 13 per-set tables had no index on `set_key`, so each set read them whole (13 million `game_stats` rows). Migration 0040 adds the indexes: a rescore of all 5,633 sets takes 3 minutes instead of about 3.6 hours, a re-ingest 0.7 s a set instead of 4 (the analyzer comes on top); no number changes. sf6.db grows by 0.7 GB (T-303).
- `code finish` keeps its sf6.db lock while a step runs (renewed for up to 12 hours per step); before, the lock could run out under a step that was still writing (T-303).
- A waiting short job (an import, one review) gets in during a long `code finish` step, between two sets, instead of waiting for the whole run (T-303).
- `finish.log` and the screen show a step's lines as they come, not when the step ends (T-303).
- `code sync` takes a new script along when shipped code imports it, and `code check` and `code ship` stop on an import of ours that a repo copy can't find. `--help` on `code sync`, `code check` and `code changed` shows the help and does nothing else (T-302, T-303).

## 2026-12-29 (Hitbox libraries for eight more characters; target-combo reach fix (T-297, T-298))
- Hitbox libraries for Blanka, Yasmine, C. Viper, Arjun, Elena, Ingrid, A.K.I. and Ed, and 2LP added to Sagat (T-297).
- Whiff punishes: the later hits of a target combo no longer lend their reach to the button that starts it, e.g. Sagat 5MK > MK (T-298). (T-297)

## 2026-12-29 (Perfect parried jump-ins are their own result (T-292))
- Jump-ins: a perfect parried jump-in is its own result now, `perfect parried`. It was stored as "empty" (or "landing punished" when the punish hit), because a perfect parry leaves no blockstun; it's read from the capture's ParryJust stat. It counts as stopped, and `parried` stays regular parries only. A fireball perfect parried under a jump counts only when that jump threw it (read from the projectile log). `defense_backfill.py history\sf6.db --jumps` corrects the stored rows: 1,109 jump-ins in 889 sets (T-292).
- The same correction moves other values: 13 anti-airs become perfect parries (the first contact decides, the air hit came after it), 4 parried, 2 blocked and 1 hit air fireballs become perfect parried, and 28 jumps that weren't stored get a row (27 of them air fireballs, which the default counters leave out). Not from T-292: 29 older rows in 6 sets take their current labels, 26 of them jump > arc special, so those jumps leave the default jump-in counters.
- quick-review-report skill: the jump-in results list names `perfect parried`. (T-292)

## 2026-12-29 (Hitbox libraries for Ken, Sagat, Akuma and M. Bison (T-295, T-296))
- Hitbox libraries for Ken and Sagat (T-295): whiff punishes in their games against the other recorded characters are judged with real reach instead of the learned contact distance.
- Hitbox libraries for Akuma and M. Bison (T-296), used the same way.

## 2026-12-29 (Wake-up reversals and OD labels corrected)
- Wake-up reversals: a special, OD or super done right as a crouch, a walk or a guard is let go of, or one whose second button came a frame late (a normal shows first), now counts as the reversal it is. 365 of 200,040 wake-ups were missed (182 ODs, 115 meterless specials, 68 supers), and 9 supers were named after the one-frame normal. A real normal cancelled into an OD or a super isn't a reversal; 11 stored ones cancelled into a super, and a Drive Reversal done after a normal and a parry, were counted and no longer are. `cli.py reversal backfill --missed` corrects the stored ones in under two minutes (T-289).
- OD labels: when the second button of an OD came a frame late, the plain id it started on was read as OD too, so every other use of that plain special in the game read (OD). The id the special turns into now carries the cost (T-290).
- The opposite case: E. Honda's OD Sumo Smash and whiffed OD Oicho Throw and M. Bison's OD Shadow Rise never read (OD), because their names in the game's files carry no OD or special mark. They're named by move id now, and a late second button is read for E. Honda's, M. Bison's and Ingrid's specials with such names too (T-290).
- Coaching rules: anti-air advice now compares the situation that led to the jump (neutral, after blocking, after attacking, or a repeat jump). (T-290)
- Juri notes: how the 236K follow-ups are entered, and that a link resets the chain (from Cheez, not checked against captures yet). (T-290)

## 2026-12-29 (Round win chance refitted; Juri notes from Cheez)
- Round win chance: weights v3, refitted on 33,884 rounds (17,603 before). Being burnt out costs about 3.9% of health on top of the empty gauge, not 2.1%; life leads, the corner (713 damage at 10,000 health, 742 before) and accuracy are practically unchanged. v2 stays readable with `--version 2`. Run `cli.py carry backfill` once to refresh stored corner carry flags (T-12).
- `sf6-drive-efficiency`: the corner is worth about 7% of max health, about 710 damage (T-12).
- `sf6-character-notes`, Juri: Fuha stocks, how the 236K specials chain, and Feng Shui Engine routes, credit Cheez. Not checked against captures yet. In these notes `,` is a link and `>` a cancel. (T-12)

## 2026-12-28 (T-286: OD wake-up reversals paid with the last Drive count as ODs; practice group rule)
- Wake-up reversals: an OD done with under 2 Drive bars, which takes the last of the gauge and burns the player out, counts as an OD with its real Drive cost and burnout. It was stored as a meterless special, so reversals faced, hit and baited read about 3% low. `cli.py reversal backfill --low-drive` corrects the stored ones in about a minute (T-286).
- `skills.py`: one more player-preferences skill is listed as local, so `skills check` passes. (T-286)
- `sf6-coach-shog`: Structure note #12 (likely), what a practice group never shows its players: list what ranked opponents do often and the group rarely does, and drill the answers before a session. (T-286)

## 2026-12-28 (Lethal check: scale borrowed super damage to the route's length)
- Lethal check: an estimated super route no longer borrows a super's damage from shorter combos unscaled, which put some long routes too high and counted missed kills that weren't there (T-285).

## 2026-12-28 (Findings recount: count every wording of a right prediction)
- `cli.py findings recount`: the prediction line counts every wording of a right call and leaves ungraded sets out; it read about a point too low (T-284).

## 2026-12-28 (Manual: ordinary words that are also player names)
- The public manual no longer replaces ordinary words, characters and moves that a player happens to be named after (Over, Power, Sagat, ...), and such a name no longer stops a publish. Other player names are still replaced and checked (T-282).

## 2026-12-28 (Blanka notes: which blocked specials to punish)
- Blanka notes in `sf6-character-notes` corrected: blocked heavy and OD Blanka Balls are rarely punished (3 of 1,046), and the move once listed as the most punished ball is OD Vertical Rolling (181 of 200 blocked).

## 2026-12-27 (Blanka's rolls by move id, and more drill options)
- Blanka's rolls are named by move id (T-274): the landing of a blocked Vertical Rolling no longer reads as Blanka Ball, the bounce of a Blanka Ball no longer as Vertical Rolling, and Backstep Rolling's own roll no longer as a plain Blanka Ball, at every strength. A roll counts as one use (it counted again at each part with another name), also when it is pressed straight out of the roll before, each with its own strength (such a roll was missing from usage, strings and some combo routes), and a blocked roll has its block punish window (it had none, so punishing it counted nowhere). Wild Hunt (H) no longer starts as Blanka Ball (H), and the follow-up roll after SA2 is its own move in the frame table. Stored sets need `reanalyze --live --char Blanka`, then `frames build`.
- Tests that a player held by a super isn't credited with the animation they are held in, and that Sagat's 5MK target combo reads 5MK~HK; the old Sagat name is gone from the analyzer's table (T-275). (T-274)
- `focus --json` prints the tracker as data, with `--peers` too; before, only `--set` read the flag (T-276). (T-274)
- `drill neutral` (T-278): `--dr-button B` picks the button after the raw Drive Rush, and the extra `normal` with `--normal B` records one ground normal of your choice (weight 1), for a slow overhead such as Kimberly 4HK; it walks in far enough to reach you. A button without frame data on that character is refused.
- `drill neutral` (T-278, T-189): the dummy moves the way the players who tested it liked. Every attack is recorded as move, attack, move, walks end in a crouch block, and forward and back walks cancel out over the random picks, so the dummy no longer creeps in (calculated drift under 1 square a minute for most characters with the recordings that are on, at most about 2; before, 11 to 33 for the two characters measured). The notes give the calculated pace and drift.
- `drill neutral` (T-278): the description says how to answer the extras that are on: anti-air the jump-in, block a low crouching and an overhead standing.
- Drill descriptions say how to play them (T-189): keep the loop running and hold the distance (neutral), reset after each try (wake-up, on block, on hit), and a reminder names the extras that are off (`drill.ON_REMINDER`). `frame_data\fat\` never ships (`framedata.INTERNAL_DIRS`). (T-278)

## 2026-12-27 (The pause after a round when the game draws faster (T-227))
- T-227: capture_replay.lua v4.4 (mods repo): the pause after a round keeps its length when the game draws more than 60 frames a second; at 60 and below nothing changes. `info.capture.draw_rate` holds the drawn frames a second of the match. Batch README, ARCHITECTURE.md and tests updated.

## 2026-12-27 (Faster recording without OBS (T-227))
- T-227: recordings without OBS are fast in three more places: before a super ending until the super starts (`super-live`), 80 frames of the last round's K.O. (`last-ko`), and from the end of the match to the result menu once the capture is saved (`after-match`). About 6 to 7 seconds less a replay by our estimate. `batch_record.py --without NAME` leaves one out. Needs capture_replay.lua v4.3; an older script records as before and the run says so.
- T-227: Critical Arts longer than 600 battle frames (C.Viper, Juri, Manon) no longer start while the game is still fast: the script looks at the last 700 frames.
- T-227: `capture_status.json` names the last saved capture (`saved`, `saved_at`). `capture_check.py` prints which faster parts were on and where a round went back to normal speed.

## 2026-12-27 (Whiff lengths, knockdown advantage, repeated moves in combos)
- One press is one press (T-263): a normal that finishes its whiff on a second action id (Cammy 2MP, Sagat 2MP and about 75 more) no longer counts as two pokes. A whiff punished in its recovery is one `got punish counter` row. Whiff rates of pokes drop, net damage per poke no longer counts a punish twice, and a blocked normal with a second id no longer reads as the attacker going on.
- New: `turns backfill [--read]` recounts the oki strings, pressure strings, pokes and after-block rows, and the steps that read them, from the captures without a full re-analysis; it resumes and holds the database only while it writes (`shotokan/turnsfill.py`; `turns_backfill.py` is a wrapper now). (T-263)
- A whiff is as long as its own let-go (T-264): whiff-punish windows run to the real end of the whiff (many normals recover 1-8 frames later when they touch nothing), so more of them reach the 15 frames that count as a chance; the 15-frame floor is unchanged. Whiffs that finish on an unnamed action id are counted too.
- A whiffed 2MK's own recovery no longer reads as a cancel, or as another 2MK (C. Viper, Ed, Elena, Blanka, Marisa). (T-264)
- Frame data: a normal's total frames when it whiffs, hits and is blocked (`len_whiff`, `len_hit`, `len_block`), from 10+ presses agreeing 90%+; `total` no longer reads the whiff's length for normals that are often cancelled. Drill dummies wait out a whiffed button's whiff length. (T-264)
- The frame data cross-check compares a reference's total and recovery with ours on whiff, hit and block, and withholds the lengths when none matches. (T-264)
- `turns backfill` recounts the whiff windows, the length facts and the 2MK count in the same pass; run `frames build` after it. (T-264)
- Zangief's j.2HP and Ed's 5[HP] are one press on their second action id. (T-264)
- Combo routes: a move used twice in a row is two steps (two Psycho Uppercuts, 2LP > 2LP > a special); a later part or a later hit of one use still isn't (T-267). `py tools\cli.py routes backfill` puts the repeats back into the stored routes from the captures. (T-265)
- Ed's Kill Switch Break (6P after 11-12 frames of Kill Rush) and Kill Switch Chaser (13 or more) are two moves with their own names, startup and block advantage (T-265). `combo_routes` keeps the Kill Rush frame and the opponent's height before the rush (`kill_rush_frame`, `kill_rush_height`; migration 0038).
- `reanalyze --char NAME`: every set with one character, after a change to its move names. (T-265)
- Knockdown advantage no longer depends on what the attacker does next (T-266): a special the game gives an unusual name (Ed's Kill Rush and Flicker, Ken's run, E. Honda's, Jamie's, M. Bison's and Ingrid's specials) counts as a new move, and so does the same move again right after itself. It read up to 50 frames too low (Ed's Psycho Blitz (H) +9 before Kill Rush, +40 before anything else).
- It also no longer ends too early on a later part of the same move, which read too high: Blanka Ball (H) +30 (was +66), Electric Thunder +39 (was +54), Ken's level 2 +36 (was +109), C. Viper's Burn Kick, Lily's Condor Dive, Cammy's OD Cannon Spike. (T-266)
- Safe jump availability, the first oki choice, the knockdown advantage per move and the Drive counted into a combo follow the corrected frame. (T-266)
- When the attacker cancels the knockdown move into something that keeps them busy (Cammy's Swing Combination into a Hooligan), the combo keeps the advantage they really had, marked `kd_busy`, and the knockdown advantage of the move and of the route (move table, combo libraries, combo efficiency) leaves it out; with only cancelled uses it shows nothing. An attacker hit or thrown before they were free has no knockdown advantage. Migration 0039. (T-266)
- New `hits backfill [--read | --set KEY] [--workers N] [--again]`: recounts these numbers for the stored combos from the captures, without a re-analysis; labels and routes stay. (T-266)

## 2026-12-27 (Metric descriptions without a personal name)
- T-268: metric descriptions no longer carry a personal name; a test keeps it that way.

## 2026-12-27 (Full re-read: throw techs on wake-up, knockdown advantage without freezes, measured startups)
- Active on wake-up and Active under pressure (T-250): how often a player does something other than block or wait at a real decision on defense, by kind of choice (reversal, Drive Reversal, button, throw tech, Drive Parry, back dash, jump, Drive Impact). New `activity.py`, ingest step `activity`, `cli.py activity show / backfill`.
- `after_block` stores the frames to the attacker's next contact and the gap before the next strike (`next_contact`, `gap`). Gaps of 1 or 2 frames have their own rate: reversals through them. Needs one `reanalyze` for older sets. (T-250)
- These metrics are internal: publishing takes their counters out of the copy the site is built from. (T-250)
- T-251: a move's measured startup no longer comes from stray contacts. The player's own projectile landing while the next button came out was counted as that button's hit (Terry's 5HK read 3 frames, it's 12; 5HP 4, it's 9; Mai's 6MP 4, it's 20). Those contacts are left out now, and a startup needs 5% of the move's contacts, or two on Capcom's own frame.
- T-251: a super's projectile startup counts from after the flash (Ryu's SA1: 7, was 64), a Drive Reversal's leaves its flash out (20, was 24), an OD move whose second button came a frame late counts as the OD version, and a move that hits before its object appears starts with the hit (M. Bison's Backfist Combo).
- T-251: a measured startup more than 2 frames from Capcom's stays out of `move_frames.json` with a mark (`startup_doubt`: the object appears long before it hits, another version's startup, or no known cause), so readers get Capcom's.
- T-251: Capcom's row for a move is found by the move's own name before its input: air moves, follow-ups and OD versions that share an input no longer read another move's numbers (Ken's OD Kazekama: 6, not Jinrai's 13).
- T-251: a startup or damage that equals Capcom's is shown even when the wiki or FAT gives another version's number (Lily's wind Condor Spire (H): 17; most of Jamie's damages, which FAT lists 10% low).
- After updating: `frames backfill`, `frames build`, then the steps in the ticket's after.md. (T-251)
- T-254: a throw tech on wake-up counts as a throw tech. When the throw was already on the player, the capture shows only the hold, and the wake-up option read "block". Also fixed: an action after a moment of standing guard, a parry on the first frame, a press that was counter-hit at once, and a button that turned into a throw tech.
- T-248: knockdown advantage no longer counts the freeze of the attacker's Drive Rush (10 frames) or super, in `knockdowns` and `hits`, for every character. Safe-jump chances follow. (T-254)
- T-255: an invincible wake-up reversal that beats a meaty has the lens "Own offense beaten by an invincible reversal", not "Whiff punished". The generated habit "Whiffed buttons punished" leaves out throws and throw techs, which have their own habits. (T-254)
- Whiff punishes leave out throws: a punished throw or throw tech has its own lens ("Whiffed throw punished", "Throw tech punished"), so `wp_hits`, the sweep and slide shares and the "Whiff punished" damage no longer count them. (T-254)
- The safe-jump check no longer reads some landed throws as teched. (T-254)
- `reanalyze --strict`: every other set is done, then exit 5 when a set failed. (T-254)
- The style label "Reversal gambler" is now "Reversal-happy", same rule. (T-254)
- After updating: `frames backfill`, `frames build`, `reanalyze` for every set, `frames build`. (T-254)

## 2026-12-26 (Automatic import from a second PC, faster reviews, Ryu's Denjin Charge)
- T-242: Ryu's moves done with a Denjin Charge are moves of their own: Hadoken (Denjin) (H) / (OD), Hashogeki (Denjin) (H) / (OD), SA1 Shinku Hadoken (Denjin), SA2 Shin Hashogeki (Denjin). They get their own startup and block advantage (Hashogeki (H): 20 frames instead of 30; Hadoken (H): -1 on block instead of -9). A plain one right after a charged one keeps its own strength.
- T-242: `denjin_charge.py` reads the charge from the move ids (gained at the end of Denjin Charge, one at most, used up by a charged move, gone at the end of the round); `combo_routes.stocks_before` is 0 / 1 for Ryu.
- T-242: the lethal check suggests a charged route only when Ryu had the charge, and never the plain version while the charge was there (the game does the charged one). The combo sheet has a "Denjin routes" section.
- T-242: `punish rescore --sets KEY,...`.
- After updating: `frames build`, re-analyze the Ryu sets with a charge, `combo_library.py DB Ryu`, `lethal_check.py` and `punish rescore` on the Ryu sets, `reanalyze --post`. (T-242)
- T-244: `inbox pull` fetches finished captures from another PC's shared folder (`capture_shares` in `shotokan.json`), checks each one against its sidecar's hash and files it; every 10 minutes with `batch\pc2_import.ps1`. It only reads over there, never replaces a capture that is here (`--differs` lists the ones that are not the same), and has switches (`--off`, `--reviews-off`), `--dry` and `--status`.
- T-244: `review-lists approve | status | hold | release | cancel`: Quick reviews start by themselves for a list with a stored approval, once it is complete; your own games, unfinished sets and sets to split are left to you. New tables `review_lists` and `review_list_ids` (migration, both empty).
- T-244: `inbox import`: one damaged capture no longer stops the others (it is named, and the command ends with exit code 1).
- T-230: `bundle export --folder DIR`; it prints the folder it looks in, and 0 captures is an error instead of an empty zip. (T-244)
- `queue run` rebuilds the personal baseline, combo sheets and archetypes once, after its last set, instead of after every set (T-245): about 10 s a set instead of 60. A stopped run leaves `sf6.db.global-pending`; the next queue run, `review ingest`, `publish auto` or `queue finish` (new) does the rebuild, and the site is not built before that.
- Faster per-set steps with the same results: per-set `game_stats` statements use the replay IDs, `history` reads the played times in one query, only the info block of a capture is read for the manifest and the ingest, Buckler battle logs are read once, quick_review_reads runs in the queue's process. (T-245)
- `queue run --workers N` (3 by default; 0 = one set at a time as before) analyzes predicted sets in worker processes while one process predicts and stores them in order (T-245): about 2 s a set, same tables. A worker refuses a set whose blind prediction isn't stored. A worker that hangs or dies is replaced and logged, and a set someone else ingested meanwhile is left as it is.
- `capturefacts.py` reads each capture once for every ingest step, shared by `queue run` and `reanalyze`; `reanalyze` no longer reads the captures again for Drive Impacts, extras and behaviour counts. (T-245)

## 2026-12-26 (Lethal check: okizeme helps links, not cancels; two coaching rules)
- T-239: an okizeme hit gives links +4 but not cancels, Drive Rush cancels or target combos, which start at contact and get what the hit type gives (Terry 2MP > Power Charge (H) is no longer suggested on an okizeme counter hit). After a raw Drive Rush or perfect parry everything still gets +4. One rule (`combo_efficiency.start_cond`, `Links.works`) for the lethal check, the efficiency table and the combo sheets; when a route drops out, the next one that works is suggested.
- T-239: what an opening needs is still learned without okizeme hits, so no opening's requirement changes (the efficiency table's per-route `requires` does, where an okizeme cancel now stands under its hit type). After updating run `combo_library.py DB --all`, `lethal_check.py DB --all`, then `character_combos.py DB`.
- T-239: "Missed lethals: super left unspent" no longer counts misses where the route taken did spend a super (a broken pattern never matched). About 10% fewer.
- `shotokan/skills.py`: one more local-only skill listed. (T-239)
- T-239: `combos/*.json` rebuilt with the sets added since.
- T-239: skills: `sf6-coach-shog` gets two rules, a meaty button pays through links and not cancels, and when to spend super that doesn't kill (SA3 on a solid confirm in a round that would end the game). `sf6-character-notes` gets `meaty-links.md`, the links that combo almost only on okizeme, by character.

## 2026-12-25 (Lethal check: combos only on the hits they work from)
- T-238: the lethal check no longer offers combos that need a punish counter or counter hit on a weaker hit (Terry 2MP > Power Charge (H)). A button cancelled into a special is timed from the frame data (startup against the hitstun left at the cancel) and checked against where the link has been landed; target combos too (Sagat 2MP > Tiger Slash needs a punish counter); links the frame data can't judge go by their uses. A special's own follow-up and a target combo's later hits are natural (`movelabels.parents`). Older captures' estimated hit types, oki, Drive Rush (raw, or cancelled from an earlier button), perfect parry, install and stun starts don't count as proof.
- T-238: one rule (`combo_efficiency.Links`) for the lethal check, the light confirms, the efficiency table and the combo sheets. `combos/<char>.json` carries the counts as `links`: rebuild with `combo_library.py DB --all`, then `lethal_check.py DB --all` and `character_combos.py DB`.
- T-238: `lethal_check.py --all` looks up a set's flagged games by replay ID, not by a scan of the whole table: about 12 times faster on a 15-set sample.
- `drc_breakeven.json` rebuilt by the re-analysis of 2026-12-24; `combos/*.json` rebuilt with the new `links`. (T-238)

## 2026-12-25 (Every move by its own name, landed throws counted once, a stopped re-analysis counts as a failure)
- T-219: every move reads by its own name, for all 32 characters. Names now come from the game's move ids (`shotokan/movelabels.py`), so target combos, follow-ups, command normals and later parts no longer show raw animation names ("5LP_DRK_TC1", "Sprint > MK") or another move's name in combo routes, usage, hits, whiffs and pressure rows. A follow-up is written `Shadow Slide (Sprint~MK)` and is one step in a route; a target combo `Bushin Prism Strikes (5LP~MP~HP)`. A strength shows once: `Dimachaerus follow-up (214P~6P) (L)`, `Dégagé (L)`. Jamie: `5LP (1+ drink)` stays apart from the plain 5LP (-3 and +4 on block), 6MK / 6HK / 4HP lose their drink mark, and the target combos that need drinks say "(requires N+ drinks)"; the mark is display only. Lily's Mexican Typhoon is no longer a throw attempt, Luke's DDT no longer a Drive Reversal. Moves whose id patch 20261217 moved (C. Viper, Ken, Yasmine) have their own name again. A projectile that lands while the player walks, dashes or rushes starts its route by name instead of leaving it empty. E. Honda's headbutt bounce and Terry's second 5HP part are no presses of their own (T-202). Strengths come from the move id where the votes are settled. A tapped and a held button that start in the same id (Marisa, Alex, Zangief) are told apart by what the move goes on into, so `4[HP] (charged)` is only a real charge; Guile's Sonic Cross has its name and frame data; an OD started out of another special keeps its (OD). Neutral pokes, combo starters, cancels, the MR band gaps, invincibility, guard and Capcom lookups, Juri's fireballs in the archetypes and the fireball / Drive Rush script (now by guard data, command grabs on their own) read the new names; measured startups and the safe-jump calibration are keyed by them. A blocked sweep with a guard part (Ryu's 2HK) counts as a block punish window. When two inputs share a shown name in move_frames.json, each shows its input. Marisa's Enfold (Scutum~LPLK) counts as a throw landed, like the other command grabs. An OD that starts for a frame or two in its L / M / H id (Akuma, Ken, Terry, JP, Mai, Luke, Juri) is one OD use, an OD paid with the last of the Drive reads OD too, its later parts keep the (OD), and a plain special done right after an OD one is plain. Captures without a sidecar read the id votes of the oldest patch. Neutral and diagonal jump buttons, and the steps of Jamie's drink target combos, have names of their own in the move frames. A held button is one press in oki and pressure strings (its extra part ended the string before, so Marisa's longer strings were cut). Juri's Fuhajin (214K) no longer counts as a fireball: it is a kick that stores a stock. Tests `test_move_names_t219.py`, `test_move_names_readers_t219.py` (scans the tools' code for names no label has any more); ARCHITECTURE.md, the diagram and GLOSSARY.md updated.
- T-221: Yasmine's rekka on patch 20261217. The patch moved Yasmine's stage ids and split some stage 1s in two, so `rekka.py` read the wrong stages: an M chain became a stage 1 plus a made-up H chain, H and OD chains were lost. `rekka.ids_on(char, patch)` reads the ids through `movelabels.MOVED` (T-219), the one table of moved ids. Before the patch, and for Jamie, nothing changes. Tests `test_rekka_ids_t221.py`; ARCHITECTURE.md.
- T-223: a re-analysis that stopped early (past the error limit, a STOP file) or whose whole-database step failed now exits 3 or 4, and a stopped `reads regen` exits 3; before, all of them ended as a success and `code finish` went on. Sets that failed below the limit, and sets without a capture, are WARNING lines, and `code finish` lists all of its steps' warnings again at the end. `code finish` puts a publish hold on (`shotokan/publishhold.py`) before its first lock step and takes it off only when every step went through: the hourly publish skips and says why, a manual publish needs `--force`, `publish hold [--clear]` shows or removes it. `reanalyze --resume` removes a leftover STOP file. A step in after.json can say how to go on when it fails (`on_fail`). Tests `test_publish_hold_t223.py`.
- T-224: every landed throw and command grab is one row in `hits`, with all of its damage. Throws whose damage lands more than 100 frames after the grab were missing (JP's and Sagat's back throw, Lily's Mexican Typhoon (H) / (OD)) and read "teched" on oki; grabs with a late or partial entry in the hit log were counted twice (A.K.I.'s Throw and Entrapment on a poisoned opponent, Alex's Throw and Power Drop (OD), Zangief's Screw Piledriver (M), Borscht Dynamite (OD) and Bolshoi Storm Buster, Kimberly's Nue Twister, Manon's Pas de Deux). Arjun's Ghastly Interrogation now shows all the white life it takes. Damage totals, throws landed, oki results and the block / throw choices follow.

## 2026-12-24 (Replays from the main menu with an optional add-on, check of hand-made copies)
- T-207: `batch_record.py --start search|menu`. The search stays the default; `menu` needs an optional local add-on that isn't part of the tools, and says so when it isn't there. `hands_off.py` switches an add-on's scripts together with ours. A replay the game doesn't start this way isn't counted as failed.
- T-207: `code check` also compares the copies made by hand (the batch and game scripts) with ours and names those that differ, and fails when a file marked as local only is in a repo folder. `code sync` never writes such a file. `code ship` lists each check under its own name.
- `export_moves.lua` reads the character names from `char_names.json`, like the copy in the mods repo. (T-207)
- `batch\buckler_replays.py` and `batch\buckler_ranking.py` brought up to date (the POST route for phase MR, T-190). (T-207)

## 2026-12-24 (README thanks)
- README: thanks to Satorha, Schmiddy, DoYouWannaTaste, Cheez and Exous for their feedback and help testing SHOTOKAN.
- README: one more thank-you, for technical support and resources.

## 2026-12-24 (Hands-off batches, faster round endings, Ed's Flicker, players who changed name, lengths end with the round)
- T-192: special strengths on Classic sides no longer depend on the capture playing the special's OD version: `shared_core_analyze.map_strength_names` takes "comes in strengths" per character and special from the move id map (`frame_data/action_ids.json`: a raw name whose ids are pinned to 2+ different strengths), unioned with the capture's own sign as before; Elena's Spinning Scythe / Rhino Horn, Luke's Sand Blast, Ryu's Tatsumaki, C.Viper's Burn Kick and about 90 more specials now get L / M / H from the button in every capture; Modern sides, OD and normals unchanged; tests `test_special_strength_map_t192.py`; ARCHITECTURE.md updated.
- T-192 (second part): the strength label's "comes in strengths" gate is the same on Classic and Modern sides, so a Modern side's special takes its strength from the move id map in every capture (the input is still never read); specials the map knows as one version whatever the button (`shared_core_analyze.map_one_version`: A.K.I.'s Sinister Slide, Blanka's Electric Thunder, Kimberly's Sprint, E. Honda's Sumo Step, Ed's Psycho Spark, Dee Jay's Jus Cool, M. Bison's Head Press and others) no longer read (L) / (M) / (H) in some captures and plain in others; a follow-up its own button picks (`button_followup`: Elena's Leopard Snap / Mallet Smash, Yasmine's Ulan / Kulog) no longer takes the starter's strength; tests `test_special_strength_gate_t192b.py`; ARCHITECTURE.md updated.
- T-192 (third part): the measured frame values carry the labels the analyzer writes (one rule, `shared_core_analyze.strength_rule` / `takes_strength`, applied by `moveframes.analyzer_labels`), so `framedata.lookup` finds "Lynx Song > Leopard Snap" or "Double Rolling Sobat" again; a move without a hitbox of its own (`moveframes.no_hitbox`: stances, runs, installs, feints, such as A.K.I.'s Sinister Slide, Kimberly's Sprint and Dee Jay's Jus Cool) no longer gives a startup, block advantage or damage taken from its follow-ups, in `move_frames.json`, `framedata.lookup` and `punish.startup`; new `cli.py frames relabel [--dry]` applies both to the table already built (sf6.db only read; keeps the old table as a `.bak` beside it); a label whose move ids hold different measured values is answered by Capcom's rows when they agree, then the wiki, otherwise by nobody (Elena's Mallet Smash is -3 again, not the boosted version's +3); tests `test_measured_labels_t192c.py`; ARCHITECTURE.md updated.
- T-192 (fourth part): where the label of a press answers nothing because it covers versions with different values (Dee Jay's Double Rolling Sobat, Ingrid's Vanishing Sun), the analyzer takes the measured value of the press's own move id, on the patch the replay was played on: startup, gap, kind and follow of oki / pressure strings, pokes' startup (`shared_core_turns.press_frames`) and the reference block advantage of strings, after-block and block-punish windows (`ref_block`). The id's value is left out when the capture contradicts it (one rule for all three: `contradicts`) or the press connected before that startup (`connected_early`; an earlier projectile's contact doesn't count). A patch's startup that its own contacts speak against isn't used (`unsupported`: Vanishing Sun's 4 frames came from 2 stray contacts of 149; it is 43); Ed's 5[HP] and moves without a hitbox stay empty. `framedata.lookup`: an id not started in the newest patch no longer silences a label whose other ids agree (Rashid's 9HK); `framedata.by_started`; tests `test_press_own_id_t192d.py`; ARCHITECTURE.md updated (one label, several versions).
- Gzipping a capture keeps its date (`intake.captures.gzip_verified`): without a sidecar that date names the replay's patch. (T-192)
- T-195: these lengths and advantages end with a round's last fight frame instead of running on through the frames recorded after the K.O. or time-over: burnout notes and `burnout_events` length / end, install length / end, projectile and doll lengths, a parry's length, `measured_adv` of strings and after-block, `hits.kd_adv` (empty when a player was only free after the round's end), a projectile's reaction time, and block-punish windows with their reach (`gamestate.fight_stop` / `fight_over`). Hits, damage, K.O.s and results are read as before. Two recordings of one replay can still differ in a few places after the end (move counts, a jump still in the air, the K.O. hit's move samples; list in ARCHITECTURE.md). Tests `test_round_end_t195.py`; ARCHITECTURE.md updated.
- T-196: Ed's 5HP is labelled 5HP, and the held one 5[HP]. Both read "SP5" before (they share the start action), so Ed's 5HPs were missing from decision presses and pokes and had no frame data. `shared_core_analyze.label_ed_5hp`, `moveframes.ed_5hp` and `HOLD_VARIES` (no table startup or block advantage for a held 5HP, whose timing depends on the hold); `shared_core_whiffs`: a whiffed Ed 5HP is timed from the press (18-frame window, was 12), and a hold or a press cut off in its startup makes no whiff row; tests `test_ed_5hp_t196.py`; ARCHITECTURE.md updated.
- T-197: `cli.py captures replace <zip or folder>` puts in captures of replays that were recorded again. Dry run by default. It refuses, by replay, a capture that is damaged or has no sidecar, fails `capture_check.py`, comes from capture_replay older than v4.0, has no projectile log or fewer objects than the old one, or shows another fight. `--apply` is refused while a long job holds or waits for sf6.db, swaps under the lock and writes the list of sets first, so a run that was cut off can be finished. It keeps the old capture and sidecar as `.bak`, refreshes what a re-analysis doesn't (behaviour cache, `capture_extras_done`) and prints the sets to analyze again, never a result. New `shotokan/intake/replace.py`, tests `test_captures_replace.py`.
- T-197: new stored counter and base metric `fireball_rounds_short`: rounds in captures from before capture_replay v4.0 that ran out of projectile slots. Their fireball counts read "at least"; the rounds stay in every metric.
- T-201: `batch_record.py --hands-off` switches the recording scripts on, starts SF6 through Steam, records and closes SF6, then switches the scripts off again, also after an error. What is switched off is one setting per PC (`"after_batch"` in `shotokan.json`: only our two scripts, the default, or all of REFramework). Files are renamed and checked, never copied or deleted; after a crash `--restore` puts back what was there. It refuses when SF6 is running, an update is waiting or a file is there twice, and stops at a window it doesn't know. It closes only the SF6 it started, and only on the main menu, CFN or a search screen; otherwise SF6 stays open and the text says what to do. `--mods status|on|off` switches by hand. For now the way to the replay search is walked by hand. New `batch/hands_off.py`, test `test_hands_off.py`.
- T-201: a normal `batch_record.py` run stops at once, with the command to use, when the recording scripts are switched off or don't answer (it used to fail three IDs on an old status).
- `capture_check.py`: comment only, finish type 4 is a double K.O. (4 of 9,393 captures). (T-201)
- T-201: the batch README and messages name the start screen exactly: CFN > Replays > Keyword Search, with the cursor on "Search by player name" (not "Search by Replay ID"; the script moves there itself).
- T-201: a hands-off batch waits until SF6 has really gone after closing it. While SF6 ends, Windows lists it for a moment without its path, and the run stopped there with the scripts still on. A process it can't name for certain is never ended by force.
- T-207: recordings without OBS now play round endings faster: the pause after a round at 3 battle frames per drawn frame and part of the K.O. at up to 15, about 4 seconds a round. Not after the last round or a round won by a super. The fight and the round end stay the same; the pause gets longer in battle frames, which nothing reads. `--normal-round-ends` turns it off, `--wait-pace N` changes the pace. Needs capture_replay.lua v4.2; with an older one round endings play at normal speed. `capture_check.py` accepts the longer pause and prints it.
- T-214: Ed's Psycho Flicker is one move. The pull after an OD or charged Flicker was labelled as a move of its own ("Psycho Anchor", with Psycho Spark's -5 on block); it is now part of the Flicker in routes, usage, hits, after-block, pressure, oki, press and projectile rows. A charged Flicker reads `Psycho Flicker (charged) (L / M / H)`, whiffed ones included, taken from the move ids, with its own frame data (L / M +4 on block, 31f / 35f); the quick one stays `Psycho Flicker (L / M / H)` (-6). OD comes from the OD move id, also on under 2 Drive bars. A quick Flicker's start and shot no longer count as two presses in strings. Two Flickers in a row are two moves everywhere: block-punish windows end where the second starts (quick L / M windows now all read -5 / -6, some read down to -90), and knockdown advantage, the hit lens, projectile reactions, Drive Impact reaction frames and the move measurements no longer run the first into the second. A grabbed Ed never gets a Flicker label. `shared_core_analyze.label_ed_flicker`, `moveframes.ed_flicker`, `capcom.find` (a charged label through its alias), `frame_data/ed.json` alias; tests `test_ed_flicker_t214.py`; ARCHITECTURE.md updated.
- T-215: a re-analysis or re-ingest no longer splits a player who changed name when an old capture has no CFN ID. The set keeps the players it was stored with; a set that comes in for the first time goes by the current name, then by the one player with a CFN ID who had that name within 30 days of the set. Fixed on the way: a new CFN ID was given to another player of the same name; it now gets its own player. `cli.py reanalyze` ends with a warning, and `player_changes` in `summary.json`, when a set's players changed, also after a run that stopped halfway and was resumed; the set's hand-written reads and habits move to the new player with it. New test `test_player_identity_t215.py`.
- T-220: `cli.py publish --help` (also `publish auto --help`, `publish prune --help`) prints the usage and does nothing else. `publish auto` and `publish prune` refuse flags they don't know, so a mistyped `--check` or `--dry` no longer starts the real thing.

## 2026-12-23 (T-193, T-197, T-199, T-200: fast recording without OBS, captures checked against the match, missing analyzer file)
- T-193: `batch_record.py --no-obs` records fast by default: every battle frame is read inside the game and the replay is fast-forwarded (about a minute a match), checked for missing frames and failed readings before it is filed. `--normal-speed` turns it off; runs with OBS stay at normal speed. The mode is put back to regular whatever ends the run, and with an older game script (before capture_replay v3.9) the run says so and records at normal speed. Sidecars say how a capture was made (`capture_mode`, `capture_version`, `playback_speed`). batch/README.md: fast and regular recording, updating a PC. Tests `test_batch_record_fast.py`, `test_capture_modes.py` (needs `lupa` and the game script).
- T-193: `batch/capture_check.py` compares every capture, with OBS too, with the real match before it is filed: both super gauges at the end of each round (needs capture_replay v4.1), who has health left and, in fast captures, the round's length. A replay can play another fight than the match after many replays in one game session. Such a capture and its video are set aside (nothing is deleted), the ID goes to `batch/ids_retry.txt` for a later `--file`, and it isn't played again before SF6 was restarted; two in a row or three in a run stop the batch. The log counts the replays of the game session.
- T-197: projectile docs and a test for work-slot numbers above 16 (capture_replay v4.0 and newer log every slot); the analyzer needed no change.
- Docs (T-193 / T-197): ARCHITECTURE.md "Recording modes and capture checks" and the diagram; docs/data-collection.md (why recording without video can be fast, checking captures against the match, projectiles missing from older captures); batch-record-replays skill (fast and normal speed).
- T-199: `kimberly_stocks.py` added. It was missing since 2026-12-18, and without it `shared_core_analyze.py` and `combo_library.py` stopped with ModuleNotFoundError.

## 2026-12-23 (T-178, T-188, T-189, T-190: training drill generators, analyzer frame-data lookup order, Buckler phase MR)
- T-178: `cli.py drill wakeup --player CFN [--vs CHAR] [--trigger down|guard|damage] [--count N]` (shotokan/drill.py): a player's wake-up options against one character as a drill for the third-party SF6 Drill Share training mod. Built from in-game tests: the game picks a trigger's active reversal entries with equal odds and ignores slot weights, so the option mix is the 10 reversal entries repeated by share (largest remainder, each kept option at least one); options are recordings built from the moves' Classic inputs, and specials with a known skill index play as native reversal entries (Type 2, frame-perfect; `NATIVE_SPECIALS`, Ryu Shoryuken confirmed). Dummy guard None; a 2-3 sentence description, with the long notes printed and in a `<drill>.txt` sidecar. Read-only on the database; drill files stay local. `paths.DRILLS` (SHOTOKAN_DRILLS / REFRAMEWORK_DATA / shotokan.json drills_dir); ARCHITECTURE.md "Training drills", diagram, tests.
- T-188: the analyzer reads every frame value through `framedata.lookup` in the order measured (move_frames.json) > Capcom (Classic rows only) > wiki: block advantage (block-punish check, strings, after-block), startup / active frames (gap, frame traps, oki first-press timing, pokes, whiff windows and the punisher's buttons), the poke rule, punish starters' startup, the minus-light throw check's jab and the first link of combo routes; `framedata.fd_value` / `wiki_key`, cached measured and Capcom answers, `SHOTOKAN_FRAME_REF` for tests; `shared_core_analyze.punish_check` keeps the check words the web repo's publish scrub expects; tests `test_framedata_lookup_t188.py`; ARCHITECTURE.md, the diagram and frame_data/README.md updated.
- T-189: `cli.py drill neutral (--player CFN [--vs CHAR] | --char CHAR) [--button B] [--button2 B] [--extras LIST] [--on LIST]`, a neutral / whiff-punish drill for the SF6 Drill Share mod, as plain looping recording playback with weighted slots and no reversal entries. Slots 1-4 are fixed and always on: walk forward and walk back (21 frames), crouch block (10 frames) and the whiffed button practised (from one player's whiffed pokes or the character's). Slots 5-8 hold the chosen `--extras` in order (second button, jump-in, raw Drive Rush > button, neutral skip from `NEUTRAL_SKIPS` (unconfirmed), Drive Impact), recorded but off unless `--on` names them. The description names the distance to hold in training squares (centre to centre), taken from the box libraries or the measured reach, and the punish button. Every drill's recorded slots now carry a name of at most 32 characters (`slots[i].name`). ARCHITECTURE.md "Training drills", diagram, tests.
- Buckler phase MR (T-190): `cli.py buckler phase-mr pull / queue / show / status` stores each player's recent (end of phase) and highest MR per ranked phase and character in the new sf6.db tables `player_phase_mr` and `phase_mr_pulls` (migration 0036); the ingest step `phasemr` queues every new set's players (no network call inside the ingest), `review ingest` / `queue run` start a background pull, `phasemr.for_prediction` gives a blind prediction only rows pulled before the set; `tools\batch\buckler_phase_mr.py` makes the two POST calls with the rankings pull's cookie, pacing and backoff.

## 2026-12-23 (T-179, T-180, T-181, T-186: wiki values out of the snapshot, economy counters, Capcom frame data)
- Docs (T-179): ARCHITECTURE.md "Frame data: ours vs internal" says which wiki values sf6.db keeps in the copied tables and how the site snapshot leaves them out; the diagram's publish node says so too.
- T-181: economy counters (shotokan/economy.py, ingest step `economy`, migration 0035): Drive / OD / super bars spent, Drive lost and gained on block, press share, damage dealt by situation and lost rounds with full super (round loser from the round results) are registry metrics over stored counters instead of page formulas; `metric_defs.internal` flags metrics.INTERNAL for the site and MCP.
- T-180: the mr-band report's oki section reads our measured move property reference (move_frames.json): "Startup / on block (measured)", a dash where samples are too few; no wiki frame values in generated reports. (T-181)
- Capcom's official frame data as an internal source (T-186): `shotokan/capcom.py` builds `frame_data/capcom/<char>.json` from a browser scrape of streetfighter.com (kept local, never synced); `cli.py framedata capcom-build / capcom-match / capcom-diff / capcom-guard / lookup`; `framedata.lookup` gives measured > Capcom > wiki; guard type reads Capcom's Properties ahead of FAT; `guard show` no longer crashes.

## 2026-12-22 (Queue planner groups sets per player pair; queue regroup; subfolder IDs and logs (T-175, T-176))
- queue plan groups each player pair's games on their own (both CFN IDs + characters, battle type), so other players' games in between no longer split a set; a pair's run ends at a gap over 5 minutes (30 in a custom room; uploads inside a set are 1-5 minutes apart, rematches after a decided set 6-10) or at 3 ranked games; untimed sets are grouped within the pair and marked `"untimed": true` (T-175).
- New `queue regroup RUN_DIR [--apply] | --scan`: re-plans an ingested run with the per-pair rule; the dry run lists the sets whose grouping changes (`regroup.json`), `--apply` exports the old sets' review layer, deletes them and writes `regroup\sets.json` for `queue run` with fresh blind predictions; groups touching a Full / excluded set or a decided ranked set are held, and `--scan --held-out FILE` lists them in one file (T-175).
- `store.delete_set` also clears the set's games from `capture_extras_done`, so a deleted set re-ingested with other games gets its press outcomes and fireball rushes back (T-175).
- `battle_log_times` reads battle logs (`*.json`) and `ids_*.txt` in `tools\batch` subfolders, and `queue plan --ids-file` reads that file's timestamp comments wherever it is (T-176). (T-175)

## 2026-12-22 (Guard type per move and low / overhead starter metrics (T-173))
- Guard type per move (T-173): `shotokan/guard.py` and `cli.py guard build FAT_JSON | show CHAR | backfill | coverage` read each move's guard (low / mid / overhead / throw / none, the first hit's, with a jump flag for air moves) from the FAT app's `atkLvl` into an internal `guard` key of the local frame data (never shipped); new column `hits.starter_guard` (migration `0034_t173_starter_guard`, ingest step `guard`); metrics `low_starts`, `low_start_damage`, `overhead_starts`, `overhead_start_damage` (ground overheads, jump-ins left out).

## 2026-12-22 (prompt audit fixes; one more local skill)
- shared-core-review: the backup text follows the one-backup-per-lock-window rule (T-150): a batch or chain backs up once at its start, a single-set ingest takes no full backup (its review export is the restore path), and `cli.py db backup LABEL` takes an extra one by hand. Removes the old "backs up unless a backup is under 2 hours old" claim.
- Skills: one more player-preference skill (`shotokan-coach-*`) listed as LOCAL in `shotokan/skills.py`, so it is never exported.

## 2026-12-22 (T-167: oki first press, real meaty timing, 12-frame oki window)
- Oki strings (T-167): the first real press of an oki string is kind `first press` (was `meaty`, which marked the first press whatever its timing); new `oki_strings.wake_active` (first active frame minus the defender's first free frame; startup from the wiki `frames`, else the measured move reference by move id) and `oki_strings.meaty` (active on or before the first free frame and still active on it); only a first press active within 12 frames of the wake-up (`shared_core_turns.OKI_WINDOW`) is oki, later strings are dropped and their presses can be pressure strings or pokes; metrics `oki_meaty`, `oki_first_timed`, `oki_meaty_pct`; migration `0033_t167_first_press` renames stored rows; old analyzer output is renamed on a re-store.

## 2026-12-21 (T-157, T-162, T-163, T-164: corner carry fix, Drive Impact context, defender-aware safe jumps)
- Corner carry check (T-157): carry is measured against the wall behind the victim at the end, so side switches count (the bare Lift Combination ender no longer reads as 4.7 squares of carry). Wall-reaching uses are now censored in a Kaplan-Meier median instead of being dropped. The corner-escape credit is built but off until the attacker's end position is recorded (T-166). New ingest step `carry`, internal metric `carry_flags` per round (base `carry_rounds`, Cammy), a Full review finding per flagged combo, and `cli.py carry backfill` / `carry check --set`.
- Drive Impact context and outcome (T-162): one `drive_impact_events` row per Drive Impact (context: combo / answer to Drive Impact / wake-up / vs committed move / cold read; game-state flags; the opponent's action and frames into it, read or likely reaction; outcome: hit / crumple / wall stun / broke their armor / armor broken / blocked and plus / blocked / blocked and punished / perfect parried / whiffed; block advantage; net damage over the Drive Impact and the next exchange), near-free chances and poker-style chances per opponent action, from the new ingest step `driveimpact` and `cli.py driveimpact backfill / show / table`; 46 public registry metrics in group Drive (per-context count, hit rate and net, likely reactions, reads, near-free chances taken, Drive Impacts per opponent action shown); migration `t162_drive_impacts`.
- Drive Impact outcomes (T-162b): a back dash (capture state NOKI) no longer reads as a hit state, so back dashes through or after a Drive Impact are whiffs / blocks again and a back dash on the start frame is a committed move ('back dash'), not a wake-up; a crumple is read from the hit's damage reaction (actID 276 / 280), so a plain hit followed by a combo is a hit; a hit that carries the opponent into the wall is a wall stun from the wall-splat reaction ids. Re-run `driveimpact backfill`. A blocked Drive Impact that pushes the opponent into the wall before the splat is a wall stun (the wall is checked up to the frame the splat begins). (T-162)
- Ticket store: `listing()` takes a source filter (case-insensitive contains), for the ticket app's From Discord tab (T-169). (T-162)
- Skills: five player-preference skills (`shotokan-coach-*`) listed as LOCAL in `shotokan/skills.py`, so they are never exported. (T-162)
- Safe jumps against the defender (T-164): the safe-jump number is now the jumper's standard number minus (the defender's fastest usable reversal startup - 5), from a per-character reversal table built from the frame data (`shotokan/wakerev.py`; invincible and anti-air reversals; a super needs its bars, an OD move 2+ Drive bars and no burnout, Lily's enhanced Tomahawk Buster a counted Condor Wind stock, marked likely in `rev_move` until checked in training mode). Ed's 10f light Psycho Uppercut gives a +42 jumper +37; Lily with a stock needs +43. An armored reversal the defender could use (E. Honda OD Sumo Headbutt) marks the knockdown "safe jump beaten by armor" instead of safe. New `knockdowns` columns (defender resources on the wake-up, `rev_move`, `rev_startup`, `sj_magic`; migration 0032), `cli.py safejump reversals [--char C]`, metric meanings updated (names unchanged). Re-run `timeline backfill` and `safejump backfill`.
- Back dash is not a hit state (T-163): `timeline.py` and `safejump.py` no longer treat the capture state NOKI (the back dash) as hitstun, so a back dash no longer opens an exchange (fewer `neutral_reset` rows) and is never taken for a knockdown hit.

## 2026-12-20 (T-159, T-160, T-161: safe by spacing, lights thrown, findings by patch)
- Safe by spacing (T-159): internal attacker metrics `unsafe_at_range_pct` (share of the player's blocked -5-or-worse moves within close / mid range that ended at mid range, the same line as the mid block-punish windows) and `unsafe_at_range_punished_pct` (how often those got punished), counters `unsafe_blocked` / `unsafe_at_range` / `unsafe_at_range_punished` from `punish.attacker_counts` in the ingest's set_stats and `punish rescore`; tests in tests/test_unsafe_at_range_t159.py.
- Lights thrown (T-160): `shotokan/lightsthrown.py` and the ingest step `lightsthrown` (set_stats / game_stats `lights_thrown`, internal per-round metric): 5LP / 2LP / 5LK / 2LK pressed on wake-up or after blocking that got thrown, likely Drive Rush and Drive Parry grabs left out; Quick reads habit "<move> on wake-up got thrown N times" at 3+ in a set, for either player; tests in tests/test_lights_thrown_t160.py.
- Migration 0030 backfills both counter families from sf6.db (about 3 s). (T-159)
- `findings recount --by-patch` (T-161): the winner-vs-loser table per patch era (sets.patch; a set spanning two patches split by games.patch over game_stats), then the measures whose winner-higher share moved 8+ points between consecutive eras (100+ sets on both sides); tests in tests/test_findings_by_patch_t161.py.

## 2026-12-20 (T-158: block punishes wording; mid-range punish windows internal)
- "Block punishes" instead of "close punishes" in the metric labels (close_punish_pct, close_punish_mv_pct, punish_windows_close[_mv]; ids unchanged), with the block punish / whiff punish definitions in the meanings; ranged (mid) block punish metrics stay internal (metrics.INTERNAL: left out of reports' group tables) and the generated Quick reads name them only as a leak ("Unsafe moves at range not punished", 5+ windows, at most 1 in 10 punished) (T-158).

## 2026-12-20 (Overnight batch 2026-12-20: T-105, T-138, T-141, T-145, T-146, T-148, T-149, T-151, T-155)
- Patch eras for the combo route libraries (T-105): `combo_library.py` writes each route's `patches` (uses per patch), `by_patch` (per-patch damage, kills, reach when two or more patches saw it) and the file's `patch_order`. The lethal check and the punish starter check judge each game against its own patch's routes: a route seen only on a later patch doesn't apply, and a route last seen before the patch still counts, marked "not seen since the patch" (it might have changed). New `lethal_chances.route_patch` / `route_stale` (migration 0029). The 2MK~Drive Rush break-even file gets per-patch entries (`_patches`, `_patch_order`); the analyzer reads the set's patch entry and marks a carried one.
- Code gate (T-138): `code land` merges an approved live change in other lines three ways against `orig\` (an unapproved live change, overlapping or touching changes, the same insertion in two places or mixed line endings still refuse), and gives a staged migration named for its ticket (`NNNN_tNNN_name.py` / `.sql`) the next free number, rewriting the references to the old number (the migration's own file, and its file name elsewhere). The approval fingerprint is unchanged.
- New `code try T-NN [--test]` (`shotokan/codetry.py`): builds the stage-over-tools test tree once, merged and numbered as land would leave it, hardlinked to one shared base copy (never to `tools\` itself). `code land` deletes it, and `code clean [--days N] [--dry]` removes marked try trees of landed stages unused for N days (never hand-built folders, never open or drifted stages). (T-138)
- New `code stages [--archive]`: lists every stage as landed / open / drifted (mergeable or conflict); `--archive` zips stages that landed more than 7 days ago. (T-138)
- New `code finish T-NN [--dry] [--from N]` (`shotokan/codefinish.py`): runs `work\<ticket>\after.json`'s after-landing steps. Steps that write sf6.db share one lock window (waits in the wait list, one backup, `SHOTOKAN_SESSION`). Output goes to `finish.log`, and a rerun resumes at the step that failed. (T-138)
- New `code ship [--commit]` (`shotokan/codeship.py`): gathers landed tickets' `changelog.md` into the tools / claude-brain / web CHANGELOGs and bumps the plugin version. It runs the leak scan (entries, title, trailer, changed files; a changed file that isn't text refuses) and the copies / skills / agents checks, then commits each repo with the trailer from `history\code-ship.json`, recording each repo as shipped right after its commit, so a rerun after a failure ships only the rest. It never pushes. (T-138)
- Tests: `test_codegate_t138.py`, `test_codetry_t138.py`, `test_codefinish_t138.py`, `test_codeship_t138.py` (temp trees, a temp database, fake git repos). (T-138)
- T-141: `character_baselines.py` splits the Drive Rush column into "Raw Drive Rush" (game_stats `raw_drive_rush` per round) and "All Drive Rushes" (every Drive Rush start in move usage: raw plus pressure, combo and whiff cancels), prints a note explaining both, and has a `rates()` seam; new test `tests/test_character_baselines_t141.py`.
- Reports (T-145): a spec with `"frozen": true` is skipped and listed by `report rebuild` and `reanalyze --post`; `report build` refuses it (and any spec that would overwrite a frozen report's page) unless `--force`. Report groups take `exclude_sets`, `played_before` and `ingested_before` (first ingest, kept on re-ingest). Tests: `tests/test_report_freeze_t145.py`.
- The damage lens "Own offense beaten by a reversal" is split by what beat the offense: "Own offense beaten by an invincible reversal" (Drive Reversal; invincible, armor or counter from frame 1 by frame data) and "Own offense beaten by a wake-up button" (normals, throws, non-invincible specials and supers); the old lens counted every move out of wake-up, lights included. New `shotokan/revlens.py`, used by the analyzer, the ingest (old analyzer output) and migration 0028 (stored hits and damage-taken shares); registry `taken_share:` / `taken_dmg:` and the Quick reads' leaks follow (T-146).
- A.K.I.'s command normals read as the input that made them (T-148): the game's motion names ATK_4HK and ATK_6MP are her 6HK (Qiu Niu, +2 on block) and 6HP (Chi Wen), so her labels, block advantage, whiff-punish windows and contact reach now match the frame data. New `shared_core_analyze.normal_input()` is the shared rule (raw name -> input, the character's label table wins), used by `whiff_reach.py` and the whiff windows. `frame_data\aki.json` reach / cancel keys renamed to 6HK / 6HP. Test: `tests\test_aki_command_normals.py`.
- Decision-press outcomes: a throw or command grab now carries its damage (it lands after the grab, median 49 frames later, up to 185), and a presser who gets grabbed reads `got throw` instead of `whiffed / nothing`. The outcome window is now `shared_core_analyze.press_outcome()`, so tests can reach it. `capture_extras` VERSION goes to 3, so `extras --all` redoes every game. `press_outcomes` throw damage was about 219 per throw (10,476 of 12,737 throws stored 0) and is now about 1,050 per throw, or about 1,250 per throw that dealt damage (T-149).
- Single-set writers queue by themselves (T-151): `review ingest`, `review full`'s re-store, the prediction store and `shared_core_db.py ingest / predict` wait in the sf6.db lock's wait list as a short job while a batch holds it (up to 15 min, `SHOTOKAN_LOCK_WAIT` overrides; a waiting line on stderr), then write in a short hold released at the end; inside a session (`SHOTOKAN_SESSION`) they never re-queue (`store/lock.py` `short_job`; tests `test_short_job_t151.py`).
- Corner carry priced in health (T-155). `winchance.corner_value(char, version)` gives the corner's worth as the cornered coefficient over the health slope at @50: 7.4% of max health, 742 damage at 10,000 with weights v2. It refits with each weights version. `MAX_HEALTH` holds max health per character, taken from the captures. New command: `cli.py winchance corner`.
- New `shotokan/carry.py` and `cli.py carry check / routes` (read-only). Combo routes are compared by carry value (damage + corner value when the route reaches the corner from that spot). The check flags a damage route taken when a carry route from the same starter was worth 300+ more. Not in reviews yet. (T-155)

## 2026-12-19 (DB lock wait list and backup retention, mid-set character switch, round win chance, Quick reads fixes)
- Reports: the neutral and oki coaching sections name each player column by its own `label`, else its own player, instead of the report subject's name; labels with brackets are no longer cut short in the button tables (T-142).
- T-150: the sf6.db writer lock gets a wait list with automatic hand-over (short jobs first, then the yielding batch, then waiting long jobs), and `db lock acquire LABEL --short --wait` (10-minute cap). Batches (queue run, reanalyze, the package backfills) offer the lock at a clean point every 25 sets or 10 minutes. There's one full backup per lock window, and none for short jobs. Backup retention is now: today all, 3 a day for 3 days, 1 a day for 14 days, the first of each month forever, within a 30 GB budget. The publish auto-prunes only after the first manual `--apply`. The publish build reads a `VACUUM INTO` temp copy and needs no lock; the hourly publish skips while a long job holds the lock, but not for a short hold.
- Mid-set character switch (T-152): a set's character per player is now the one played most games (ties to the first), not game 1's; the ingest warns on a switch; migration 0027 recomputes stored sets; new `shotokan/chars.py`; the MR step takes MR start / end from the set's character and observes no MR change across a switch; the 2HP flow (okiflow) and the report sections `hardest_matchups` / `matchups` count by each game's character; tests `test_set_main_char.py`.
- Round win chance (T-12 step 2): new `shotokan/winchance.py`. It gives P(win the round) from one game-state timeline row at read time, from health, Drive, burnout, super, corner and round / game point. It is state only and antisymmetric, so the two players' chances add up to 1.
- New weights file `winchance_weights.json` (versioned). The new commands are `cli.py winchance fit [--since DATE] [--dry]` and `cli.py winchance show SET_KEY [--game N]`.
  - `fit` uses mirrored rows, weights each round once and runs a 5-fold CV grouped by set. It prints log loss, Brier and ECE against a health-only baseline.
  - `show` prints the per-round line and the 3 biggest swings per game (combo, burnout, super, wake-up).
- Game-state timeline: ticks every second over the whole round (`TICK_UNDER` 40 -> 100). Run `cli.py timeline backfill` to bring older sets up to date.
- Tests: `test_winchance.py` (antisymmetry, monotonic in health, swing sign, game point, fit round-trip) and `test_timeline_ticks.py` (full-round ticks).
- quick_review_reads (T-153): "Counter hits in pressure" (habit and story row) counts only counter hits in the player's pressure (it counted every counter hit and punish counter in the set); punish counters in pressure are named apart in the fix text.
- quick_review_reads (T-153): the "N anti-airs" story row is Worked well only with a real edge (no fewer anti-airs than the opponent, an anti-air rate on free jump-ins at the pool median or better and no worse than the opponent's); never beside the "Anti-airs X vs Y" leak.
- quick_review_reads (T-153): "Throws landed" is a strength only when the throws outnumber the opponent's techs; the Drive Rush leak drops "Raw" (it counts every Drive Rush hit); the summary finding and read evidence say "Counter hits + punish counters".
- tests: test_quick_reads_t153.py (8 tests on a hand-built set).
- New `py tools\cli.py reads regen [--sets KEY,...] [--dry]` (`shotokan/readsregen.py`): re-writes the generated Quick reads and habits of every stored set whose rows were all generated (source label kept; hand-written reads, Full / Tournament sets and review_docs untouched), as a long job under the T-150 lock rules (session lock, one backup, a chunk per set), and prints rows changed / added / removed per habit; `--dry` runs on a temp copy.
- quick_review_reads: the "Hit out of your Drive Rush or Drive Impact" leak, its fix and training block now come out; its key didn't match the analyzer's lens name "Drive Rush / Impact checked".
- Removed `ranked_build.py` (the retired quick-dashboard's ranked-set builder, unused) and `SHOTOKAN_RANKED_DIR` from `.env.example`; a test checks nothing in tools/ names it.

## 2026-12-18 (Terry Burning Knuckle labels, relabel-aware capture extras)
- Terry: 214LP (Quick Burn) is now labelled 'Burning Knuckle (Quick Burn) (L)' / '(OD)', beside Burning Knuckle (M) / (H) / (OD) (T-140, shog). The frame data aliases and `invuln.NAME_ALIASES` follow.
- capture_extras redoes a game when either character's labels change. Migration 0026 adds `capture_extras_done.labels`, the per-character `label_signature`, so a relabel no longer needs `extras --force` (T-140).
- Frame data: an id with too few post-patch starts to decide (status 'unknown') keeps the previous patch's OD / strength (`status_carried`), so Terry's OD Power Charge / OD Quick Burn / OD Burning Knuckle no longer show as extra 236LK / 214LP rows. An OD alias that already names two buttons is no longer doubled ('214LPHPP') (T-140).

## 2026-12-18 (move labels, punish reach after moving, Kimberly cans, whiff reach, findings recount, skills audit)
- Analyzer labels (T-127 / T-135): Terry's Power Charge (236K), Burning Knuckle (214MP/HP) and Quick Burn (214LP / OD) were mixed up; the LP Quick Burn no longer reads as OD (`NAME_EX_NOT_OD`). Sagat's Tiger Nexus follow-ups are named Mighty / Greedy / Nova Tiger (LK / MK / HK); E. Honda's Sumo Step slaps are Teppo Double Slap / Teppo Triple Slap. Frame-data aliases for the new labels.
- Block punish windows after moving first (T-106): per-character walk speed, forward dash and raw Drive Rush measured from the captures (`shotokan/approach.py`, `frame_data/movement_measured.json`). New with-movement window counters and metrics `close_punish_mv_pct` / `mid_punish_mv_pct` sit beside the unchanged stand-still ones; `punish_windows` gains `defender_drive`, `reach_still`, `reach_moving` (migration 0025).
- Kimberly's spray cans (T-136): `kimberly_stocks.py` tracks the can count from her action IDs (likely: starts at 2, carries over rounds, refill +1, OD refill to 3, cap 3). Refill and Double Spray Cans named from the move list; the old "Spray can (smoke)" is Hidden Variable. A can's hit is credited to the can; in oki and pressure strings a can is a press with its own result (new kind `can`, end reason `can hit`). Combo libraries and the lethal check count cans like Mai's flame stocks.
- Whiff punishes (T-137): a punished whiff with 15+ frames of recovery counts as a chance whatever the reach estimate says; the box test runs whenever the punisher has a box library, and whiffers without one use a learned hurtbox front (`frame_data/whiff_front.json`, `cli.py whiffs learn`). A button already out counts as free when it is the one that hits and started after the whiff. Fixed: moves whose action ID changes partway (Sagat 2MP, Cammy 2MP / 5HK) were read as a second whiff or dropped. New `cli.py whiffs backfill`.
- Findings recount (T-107): notables against same-set opponents, spectra by MR band, damage taken by lens, style labels, player archetypes and set styles are now parts of `findings recount`, which runs about 20 times faster with the same numbers. Metrics `taken_dmg: <lens>`.
- Skills audit (T-100): sf6-character-notes split into a core plus one reference per character; one loading map for Full reviews; shorter skill descriptions; Maj handbook and MR-band skills trimmed into references; sf6-review-dashboard retired (its datasets moved to full-review-report).

## 2026-12-18 (frame data inputs and order)
- Frame data inputs in one notation (236[HP] held, 236P > 2K follow-up, 4MP~4HK target combo, [4]6P charge); missing inputs filled from the cached move names (specials, follow-ups, holds, supers by level), the captures winning a disagreement; every strength version shows its strength (236LP / 236MP / 236HP, j.214LK); a strength-less row beside its strength versions takes its voted strength, the missing one, or becomes a variant; a move that is one whatever the button is listed once (Ryu's Denjin Charge: 22P; moveframes.ONE_MOVE); export in the frame data tab's order; normals named for the hover (`invuln build` writes `move_names`); the cross-check keeps the old keys so the publish gate doesn't move (T-132).

## 2026-12-18 (damage formula)
- Frame data: counter-hit / punish-counter damage by formula (1.2x; on most multi-hit moves the first hit only; 610 of 612 moves on counter hit, 519 of 521 on punish counter); damage_ch / damage_pc / drive_damage_pc stay internal, the export carries damage_formula; the formula report lists damage exceptions (T-130).

## 2026-12-18 (frame data: one normal value per move)
- T-128: frame data, one normal value per move (a clean hit on the first active frame; few samples, never a meaty fallback). Counter hit / punish counter / Drive Rush by formula (+2 / +4 on hit, +4 on block and hit, additive), with the measured values kept as an internal check and `frames formula` listing exceptions and hit effects (crumple, wall splat, spin, launch, knockdown from the victim's reaction id). Air normals and dive kicks vary with height; specials vary with spacing (typical + best; distance fit proposed only). Total and recovery shown X(Y), on contact (whiff); active frames from the meaty spread for ground normals (94.5% agreement with references). Best meaty value stored internally only. `move_frames.varies`, migration 0024.

## 2026-12-18 (rekka outcomes, Yasmine rekka-like)
- Rekka chains (T-125): the defender's real choice after each blocked stage is kept ('hit by next stage' is now an outcome); walked forward / walked back split from waited; per-stage outcome and damage columns (`s<n>_out`, `s<n>_out_dmg`, `s<n>_def_wait`, `s<n>_next_lead`); a press wins within 30 frames (was 90); every press counts, with continued / stopped counters and metrics; `rekka table` prints continued / stopped x choice with outcomes; migration 0023.
- Yasmine's Daloy ng Tubig > Alon > Alon 2 is stored as a rekka-like chain (`rekka_chains.kind`) with its own counters `rkl_*` / `rkld_*` and metrics `rekkalike_*`, never pooled with Jamie's rekka; per-character rekka definition (branched, enhanced, kind).
- Analyzer: Yasmine's second Daloy ng Tubig follow-up (`ATK_SPA_236P_03`) is labelled "Alon 2" (it read "Alon", merging rekka stages 2 and 3).

## 2026-12-17 (move property reference)
- Move property reference (T-114 Phase 1): every move measured from the captures, keyed by the game's action id: startup, total, block / hit / counter-hit / punish-counter advantage (Drive Rush and vs-burnout cases kept separate), damage, Drive and super gauges, hitstop, knockdown advantage, reach and cancels, each with its sample count and few-samples / carried / changed marks. New ingest step `moveframes`, tables `move_obs` and `move_frames` (migration 0022), `cli.py frames backfill|build|check|show|modern-sets|patchmap|verify-labels`, `frame_data/move_frames.json` and the move id map `frame_data/action_ids.json`. An internal reference check sets the publish gate (every field 85%+).
- T-117: Modern-control specials take their strength from the move id map instead of the Modern input (97% agreement, was 42%); Classic labels unchanged.

## 2026-12-17 (report flow block)
- Reports: new block `["flow", {cols, nodes, edges}]` in `shotokan/reports/render.py` draws a flow chart as inline SVG (fl-* classes in `reports/style.css`); used by the Cammy 2HP flow report. Test: `test_report_flow.py`. Documented in the shotokan-report specs reference.

## 2026-12-17 (frame data: our own fields only; 2HP flow executed advantage)
- Frame data out of public places (T-118): `code sync` copies `frame_data/` through `shotokan/framedata.py`. Character files keep only SHOTOKAN's own fields (measured `reach` / `reach_vs_move`, `cancel`, hand marks `poke_class` / `sweep` / `slide`, `aliases`). The SuperCombo wiki's `block_adv`, `frames`, `hit` and `stand`, and FAT's `invuln` / `invuln_moves`, are no longer shipped; punish, whiff-punish and frame-trap checks are thinner from a public copy until measured values arrive (T-114). Adds `frame_data/startup_measured.json` and `frame_data/README.md` (what ships, how to add your own values). `code check` flags wiki fields left in a repo copy. Tests: `test_framedata_public.py`.
- 2HP flow (T-121): an unmeasured blocked 2HP takes its setup's properly executed advantage (heavy Spiral Arrow > dash +3, 5LK frame kill +4, Drive Rush about +5; marked likely), not the measured mode. The measured value still sets the class and gap; when it's lower the row gets an execution note ("late dash or 2HP: +1 measured, +3 possible"). New "Setup execution" summary: possible vs typical advantage and done right N of M per setup. GLOSSARY: Possible advantage, Typical execution. full-review-report reads the execution note.

## 2026-12-17 (special-name labels, rekka chains, writer lock everywhere, 2HP flow, test suite)
- Analyzer: one special-name rule for the OD (2-bar Drive drain) and strength-from-input labels across every name style (`SPA_`, `SPA<n>`, `ATK_SPA_`, `SP_`). Jamie's specials get strengths and real OD; Yasmine's Daloy ng Tubig and Alon, Terry's Rising Tackle / Crack Shoot and Ed's Psycho Flicker get strengths and OD (T-109, T-112). Jamie's rekka stage names: Freeflow Strikes 2/3, Freeflow Kicks 2/3, Freeflow Strikes (enhanced) (T-109). 500 Jamie / Yasmine / Terry / Ed sets re-analyzed; their route libraries rebuilt.
- Rekka chains (T-110): `shotokan/rekka.py`, ingest step `rekka`, table `rekka_chains` (migration 0021), metrics `rekka_chains`, `rekka_stop_s1-3_pct`, `rekka_def_s1-3_press/wait/hit_pct`; `cli.py rekka backfill|show|table`. Jamie defined.
- Writer lock everywhere (T-97): every sf6.db writer opens it through `store.connect` (writer lock + ensure): `flag_ranked_notables`, `archetype_calibrate`, `spectra_calibrate`, `projectile_backfill`, `turns_backfill`, `shared_core_structure.backfill`, `lethal_check`. Read-only scripts open `mode=ro`; a test fails on any writable `sqlite3.connect` outside the store. Backups are atomic (`.tmp` / `.gz.part`, renamed when whole); `backup_recent` reuses one only while sf6.db's content marker is unchanged (`sf6.db.backups.json`). `queue run` backs up once per run. Lock path is realpath + normcase; an unreadable lock file is retried before refusing.
- `publish auto --combos` rebuilds the combo sheets in-process through the new `character_combos.rebuild()`; the child process it used to start was refused by publish auto's own lock (T-119). `character_combos.py --dry-run` opens sf6.db read-only. Ticket tracker backups are atomic.
- 2HP flow (T-115): `cli.py focus 2hp-flow SET_KEY|--player NAME [--since DATE]`, a read-only Cammy oki 2HP flow and EV model (`shotokan/okiflow.py`; `focus.flow_check` / `flow_text`). Per blocked oki 2HP: setup, advantage (measured, or inferred "likely"), choice (frame trap, frame trap + Drive Rush, stagger, throw, shimmy; true blockstring for gap < 0 and gap 0 as its own class; gap = startup - 1 - advantage, checked against capture frames), defender response, approximate EV, the model's mix and pick, followed the flow; then the session mix vs the model, option EVs by advantage with case counts, and misses. GLOSSARY: 2HP flow, Gap 0, Stagger, True blockstring, Turn value.
- Test suite (T-89): `cli.py test [-k] [--stage DIR]` runs `tools/tests/` (pytest, added to requirements.txt); `code land` runs it before landing (Rule 13: a code change brings a test).
- Removed one-off scripts (T-88, T-97): `attacker_hp_backfill.py`, `burnout_backfill.py`, `carry_backfill.py`, `doll_backfill.py`, `game_stats_backfill.py`, `install_backfill.py`, `lens_backfill.py`, `lethal_backfill.py`, `stun_backfill.py`, `relabel_moves.py`, `relabel_resolve.py`, `_bak_analyze_capture_1122.py`; `cli.py reanalyze` covers them.
- Skills: full-review-report adds a "2HP flow" section for Cammy players; sf6-coach-shog 2HP flow rules; sf6-fgc-glossary "Rekka"; character-notes and capture-data reference touch-ups.

## 2026-12-17 (punish reach rule, re-measured reach, MR-band skill)
- Punish windows (T-104): a starter's reach now comes from frame_data (`reach_vs_move` with 5+ contacts, else `reach` with 3+); "yes" within its 90th percentile + 0.1, "no" past the midpoint of the 90th percentile and the max + 0.3 (R6). Library route `max_dist` no longer extends it. Raw action names are not starters (punish and `combo_library`); starters with no startup are skipped instead of making windows unknown. `punish rescore` also recounts `punish_windows_*` / `punishes_landed_*`; new `punish audit` lists suspect routes and starters without startup. `combo_library`: a route's starter is its most common named starter, `max_dist` only from the uses it opened, raw-only routes left out. Mid punish windows across all sets 7,518 -> 6,791. Mid punish rates count stand-still windows only (moving-forward punishes: T-106).
- `frame_data/*.json` reach re-measured with `whiff_reach.py` on all 6,469 captures (was 720); combo route libraries rebuilt.
- `sf6-mr-band-coaching` updated from the 2026-12-17 band recount.

## 2026-12-17 (code approval gate, frozen runs, ingest savepoints, Drive Rush lens, player-styles skill)
- Code approval gate (T-80 / T-83, ADR 0007, ARCHITECTURE.md Rule 12): engineers stage changes in `work/<ticket>/stage/`; the coordinator lands them with `cli.py code land T-NN [--dry]` (refuses stale, non-compiling or drifting stages, records the approved code fingerprint in `history/code-approved.json`, runs `code sync`). New `code approve` and `code status`. On unapproved code `publish auto` defers, `store.ensure()` refuses pending migrations on the live sf6.db, and a manual publish needs `--force`. New `shotokan/codegate.py`.
- Code version per set and frozen runs (T-84): every ingested set records its code in `sets.code_version` (migration 0019; `cli.py db code-versions`). `reanalyze` and `queue run` run from a frozen copy of the code in the run folder (`shotokan/freeze.py`), so edits during a run can't split it across versions.
- Ingest steps all or nothing (T-85): each step runs in its own SAVEPOINT; a failed optional step is rolled back, logged to `history/ingest-failures.log`, and the set continues. Steps can no longer commit on their own (`lethal_check.check`, `ingest_set`, `link_prediction` take `commit=False`; `corner_time.store` no longer calls `ensure()`).
- Behaviour cache moved to `history/beh_cache.json` (T-86; `paths.BEH_CACHE`, `shotokan/behcache.py`: atomic write under its own file lock, moved once automatically). `db restore-backup` takes the writer lock alone and refuses while sf6.db is open elsewhere; `db restore-review` writes under the lock.
- Analyzer (T-87): a hit on a player in a Drive Rush now gets the damage lens "Drive Rush / Impact checked", like a Drive Impact; a hit on a Drive Reversal never does.
- New shared skill `shotokan-player-styles` (T-101): archetypes, set styles, spectra, style labels and the profile line; one High / Medium / Low confidence scale; what to test first per archetype. The spectra reference moved to it as `player-styles-measures.md` (10+ sets; history in a Changes list). `player_archetype.confidence()` (bootstrap share 0.7 / 0.5) shown in the archetype evidence. Migration 0020 normalizes set-style fields that named a set style and relabels old Temperament (defense) strings to Reversal timing / Delay timing. Stale "eight spectra" fixed.
- Docs: `tools/docs/GLOSSARY.md` player-style terms; ADRs 0001-0007 in `tools/docs/adr/` (SQLite, one writer, registry metrics, one ingest path, spectra against the character, test fixtures, stage and land).

## 2026-12-17 (spectra after the T-71 audit, super names, Uncancelled 2MK)
- Spectra settled after the T-71 audit (T-73 / T-74 / T-76 / T-77, design settled in a grilling session; terms in `tools/docs/GLOSSARY.md`, new):
  - Temperament (defense): ends Reversal timing <-> Delay timing.
  - Temperament (offense): counts only blocked attacks that leave the player minus. Ends Presses when minus <-> Respects minus. `behavior.py` `offm_*`, `beh_cache` v2.
  - Button economy: Press value is now its qualifier, worded observant / passive. Labels Observant, Passive, Button taker, Volume presser.
  - Offense mix x Temperament (offense): labels Tick-thrower, Judoka, Turn-Stealer, Turn-Taker.
  - Drive spending: Resource use with Cash-in as its qualifier; internal.
  - Poke volume added.
  - Neutral renamed Jumping; forward jumps taken out of Risk tolerance.
  - Composure, Adaptability and Variety dropped (migrations 0017, 0018; table `style_labels`).
  - Profile labels only when they held in most of a player's sets; `spectra.profile_line` and report section `profile` (T-75).
- New metric Uncancelled 2MK: `shotokan/uncancelled.py`, ingest step `uncancelled`, `cli.py uncancelled backfill`. Hand list `behavior.UNCONFIRMABLE` for other mediums that can't be confirmed.
- Supers named (T-78), from SuperCombo frame data:
  - JP: SA1 Chornobog, SA2 Lovushka, SA3 Interdiction.
  - Dee Jay: SA1 The Greatest Sobat, SA2 Sunrise Festival, SA3 Weekend Pleasure.
  - Marisa: SA3 Goddess of the Hunt; SA2 Meteorite (was "SA2 Phalanx").
  - Alex: SA1 Raging Spear, SA2 Sledgecross Hammer, Omega Wing Buster, SA3 The Final Prison.
  - Critical Arts of AKI, Dhalsim, Jamie, Kimberly and Rashid.
  - Route libraries rebuilt for 10 characters.
- New commands: `cli.py extras [--force | --old-super-labels]`; `reanalyze --post --steps a,b`. Reanalyze now runs inside a held session lock.

## 2026-12-16 (night: full re-analysis, arc specials, slides, counter-hit confirms, route libraries)
- Full live re-analysis of every set (2,701 sets, 0 failed) with the day's analyzer changes; post phase rebuilt spectra cut points, archetypes, MR bands, findings, reports and `drc_breakeven.json`.
- Throw situations read from the grab, not the damage frame (T-7): neutral throws 17,484 -> 7,212, oki 3,522 -> 8,921, pressure 2,145 -> 7,012. Sub-3-bar combo Drive Rush cancels counted.
- Arc specials (`jump_ins.jump_type = 'arc special'`, kept out of the default anti-air counters; `*_all` / `arc_*` counters): dive kicks and jump-arc changers only (Cammy Cannon Strike, Jamie Luminous Dive Kick, Lily Condor Dive, C. Viper aerial Burn Kick, Mai Musasabi no Mai, Dhalsim Yoga Float / Comet / drills, Blanka Rainbow Rolling, ...); rising DP-like specials are never arc specials.
- Slides (`shotokan/slides.py`, `cli.py slides mark`): Blanka 3HP, Dhalsim slides, Elena / M. Bison / Manon 3HK, Kimberly 3MK. A.K.I. Sinister Slide and JP 3HP are not slides.
- Kimberly's air command grab is named Nue Twister (was Tengu Stone).
- Damage lens 'Drive Rush / Impact checked' reads the victim's move before the hit (it had only caught armor-absorbed hits since the armor fix).
- Counter-hit confirm rates for ground lights (T-66): `lethal_check.light_confirm`, `lcf_*` metrics, `cli.py counterflags lights-backfill | lights`. Notables convert 47% of counter-hit lights, 80% of punish-counter lights.
- Combo link learning only from captures with counter flags (T-63): `combo_efficiency.link_cond`, `character_combos.learn_drc_links`, `lethal_check.drc_needs`; `combo_library` writes a per-route `flagged` count. Route libraries rebuilt (7,925 seen routes) and the lethal check re-run on every set (T-60).
- Patch tagging (migration 0016 `patches`), round states (0015), report spec `exclude` option, counter metrics only from flagged captures (T-61), safe-jump classes, T-36 / T-37 / T-56 / T-29 / T-53 / T-65 changes (ARCHITECTURE.md).
- Skills: sf6-character-notes (Cammy 2HP frame advantage follow-ups, 2026-12-17 rules), sf6-coach-shog safe-jump classes, shotokan-report `exclude`. Web checkout path is `Docker\web`.

## 2026-12-16 (ticket tracker, reanalyze, review and analyzer fixes, 2MK counters)
- Ticket tracker (`shotokan/tickets`, own `history/tickets/tickets.db`, append-only event log): `cli.py ticket add/list/show/approve/reject/defer/start/done/reopen/note/decided/import todo/backup`; goes through the local ticket app's API while it serves the file (SQLite locking doesn't cross Docker bind mounts). The app lives in its own private repo (ticket-tracker).
- `cli.py reanalyze` (`shotokan/reanalyze.py`): re-analyzes and re-ingests every stored set through the normal ingest, keeping the review layer; one session lock (waits, renews), one backup, `--resume` / STOP file, error limit, `--dry`, `--workers`, `--limit`, `--sets`, a `--post` phase (combos, spectra_calibrate, archetypes, recount bands, findings, report rebuild, recount drc --write) and summary.json. Writing the live sf6.db needs `--live`. `review.ingest` takes precomputed capture facts; `store.lock.renew()`.
- 2MK~Drive Rush per-set counters (T-47): ingest step `drc` (set_stats / game_stats `drc_*`), registry `drc_2mk_*`, `cli.py drc backfill`, `recount drc --bands`, report section `drc` part `bands` plus `group` / `by: "band"`.
- Review: players matched by player_id / CFN, not by sf6.db name (renamed players' round results were wrong); `review full --dry`; digest, ingest focus and quick reads resolve focus and round winners by capture name, CFN ID or past name. `focus --set` defaults to the set's focus player; targets per character.
- Analyzer: throw situation read from the grab, not the damage frame (wake-up and blockstring throws were stored as neutral); a Drive Rush cancel under 3 bars that empties the gauge is a cancel (`cancel_drop`); hits on armor are hit_kind 'armor' (no route, kd_adv, lethal chance or outcome); Drive Impact's duplicate count-0 hit no longer joins the previous combo; one knockdown-advantage rule (`attacker_free`) shared with safejump (a cancel off the last hit or a move's own `_End` part no longer counts as free); frozen attacker frames no longer count in measured punish-window advantage; unpunished windows out of every fast-enough starter's reach aren't counted as missed (`punish.window_reach`).
- Analyzer (Ryu Full reviews batch): prefix-less specials are moves (`is_move`: E. Honda Sumo Headbutt / Sumo Smash ...); names for E. Honda SA1 / Sumo Spirit, Manon supers, Akuma Misogi (no super); GRD_ poses are blocking; a counter hit on a proximity-guard victim is "pressed out of guard (likely)"; whiff-punish vs unsafe-move and wake-up punish vs reversal labels; throw-tech window from the throw's start; punish windows keep moves whose action id changes under one name; burnout cause on the emptying frame.
- Spectra: 0 throws scores Strikes; at or below the character mean never scores past the middle. Fixed: per-game focus MR after a side swap.
- shared_core_db.py history / odds / sql / flags: read-only, no backup or writer lock.
- Skills: sf6-coach-shog (safe-jump classes, T-42), sf6-drive-efficiency (kd_adv rule, armor), full-review-report / quick-review-report (`review full --dry`, CFN matching, `focus --set`), player-spectra reference.
- Docs: ARCHITECTURE.md, architecture diagram, metrics.md, data-model.md.

## 2026-12-16 (2MK~Drive Rush break-even recount, super insurance)
- `cli.py recount drc` (`shotokan/drc.py`): the 2MK~Drive Rush break-even per character, win split by player-set and per-player cancel split, with `--exclude-player` for the bias check; `--write` backs up and rewrites `drc_breakeven.json` (same keys; now about 8,470 cancels, from 3,273). Characters under 20 cancels are left out; C. Viper's Drive goes to super jump cancels. Replaces work/drc-2026-12-04. Report section `drc` (parts characters / winsplit / players, `exclude_player`).
- Super insurance from matched round loss: burnout_events, invincible super available vs not, matched on health-lead band x corner x timer band (Mantel-Haenszel), converted with the win-% per health point from the same burnouts; lethal burnouts left out. Pooled 452 damage-equivalents; a character's own value needs 50+ matched burnouts per side and SE of 4 points or less (Mai, Ryu). Replaces the damage-per-second comparison. `reversal calibrate` backs the file up before writing.
- Skills: sf6-drive-efficiency (recount drc).
- Docs: ARCHITECTURE.md, architecture diagram.

## 2026-12-16 (wake-up options, burnout, installs, safe jumps, sweeps, C. Viper super jumps)
- Wake-up options (`shotokan/wakeup.py`, migration 0009): every wake-up gets the defender's option (block, reversal by kind, jump, back dash, parry, throw tech, button) and its expected value; invincibility ranges per move in `shotokan/invuln.py` (`cli.py invuln build`, reads the FAT app's copy of the wiki notes; the downloaded file and frame_data stay local).
- Burnout events (`shotokan/burnout.py`, migration 0010, ingest step `burnout`): each burnout with its cause (spending vs blocking vs getting hit), health lead, corner, length and outcome; `shotokan/gamestate.py` (`state_at`) gives health / Drive / super / corner at any frame.
- Install tracking (`shotokan/install.py`, migration 0011, ingest step `install`): Juri Fuha stocks, Guile, Blanka, C. Viper Lv1, Jamie drinks and Yasmine; the `install` column on oki / pressure strings, pokes and press outcomes.
- Safe jumps on oki (`shotokan/safejump.py`, migration 0012, ingest step `safejump`, table `knockdowns`): every knockdown's advantage vs the jumper's number (Chun-Li 46, Zangief 43, A.K.I. 44, others 42, Dhalsim setup jumps), the first oki choice, jump class (safe / meaty / late / empty / setup), distance check, perfect vs regular parry, landing advantage, Drive lost and follow-up; `safejump_calibration.json`; 40 metrics (`safe_jump_*`, `oki_choice_*`, `empty_jump_*`, `safe_jump_faced_*`); `cli.py safejump backfill / rescore / show / table`.
- Sweeps (`shotokan/sweeps.py`, migration 0013, ingest step `sweeps`): frame_data sweep marks (2HK except A.K.I. / Ed, plus approved extras and slides, shog 2026-12-16), metric `whiff_punish_sweep_pct` (wp_hits / wp_sweep / wp_slide), `cli.py sweeps mark / backfill / table`.
- C. Viper super jumps (`shotokan/superjump.py`, migration 0014): High Jump read as a jump (SJUMP), Drive category Super Jump (`resources.drive_super_jump`) with her 1-bar follow-ups counted as OD, an SJC step in combo routes and strings, `jump_ins.jump_type` / `cancel_from` (super jump cancels left out of jump-in counts; metrics `super_jump_cancels`, `super_jumps_raw`), burnout spend 'Super Jump'. Usage now counts the bare DRIVE_RUSH action (Chun-Li, C. Viper). `cli.py superjump backfill / show / table`.
- Fix: string, poke and press rows are inserted by column name (`shared_core_db.STRING_COLS` / `POKE_COLS`); ingest broke after the install column.
- Fix: install tracking no longer reads a grabbed player as installed (55 false activations removed).
- Skills: sf6-coach-shog (safe jumps: +42, A.K.I. 44, Chun-Li 46, Zangief 43, Dhalsim setups, perfect-parry mind game), sf6-character-notes (C. Viper super jumps and Drive, C. Viper / Chun-Li Drive Rush baselines), sf6-drive-efficiency, capture-data reference.
- Docs: ARCHITECTURE.md, architecture diagram, metrics.md, data-model.md.

## 2026-12-16 (punish starters, coaching spots, throw share, fixes)
- Punish starter chosen vs best available: punished block-punish windows are linked frame-exact to their punish combo and get their advantage from the capture's margin_frame (99.7% known, from 36%); new `shotokan/punish.py` (ingest step `punish`, `cli.py punish backfill / rescore / show`), migration 0008, metrics `punish_starter_optimal_pct`, `punish_damage_gap` and their -4..-6 / -7..-10 / -11+ splits; measured startups (`frame_data/startup_measured.json`, local); `capture_combos()` split out of `analyze()` (output unchanged); punish windows name both characters (every move named with its character, shog 2026-12-16); `punish_backfill.py` wraps `punish backfill`.
- Coaching spots (`shotokan/spots.py`, ingest step `spots`, `cli.py spots backfill / show`): `gapped_light_pairs_pct` (light > non-light follow-ups gapped 1-15 frames; 16+ frame delays left out), `keypoint_rev_cover_pct` / `keypoint_rev_hit_pct` (opponent wake-ups at round point, FTn game point, or where an affordable reversal would kill), `minus_light_throw_taken_pct` / `minus_light_throws_taken` (measured advantage only). Three focus items, targets at the Cammy notable / 1,900+ peer values.
- Throw share of turns (`tickthrow.turn_share`, in the `tickthrow` step): set_stats `ts_*`; metrics `throw_turn_share_pct`, `oki_throw_share_pct`, `pressure_throw_share_pct`, `cmd_grab_turn_share_pct`, `knockdowns_scored`, `throw_connected_landed_pct`. New report section `win_vs_expected` (`reports/winrate.py`): actual vs MR-expected win rate binned by any registry metric.
- Wake-up reversals: a meaty that "whiffs" through a reversal that hit or traded is now `meaty` (beaten), not `bait` (332 rows fixed by `reversal backfill`).
- Writer lock: `queue run` takes a session lock (`queue-run-<pid>`, `bind_pid`: stale as soon as its process dies) and passes it to its child steps through `SHOTOKAN_SESSION`.
- queue run: a set counts as done only when its games are in sf6.db; meta.json written in one step; a rerun after a failed ingest reuses the stored blind prediction (never replaced). New `review.folder.stored_prediction`.
- Encoding: ingest, analyzer, blind manifest, quick_review_reads and the spectra cache read and write UTF-8 explicitly (`shared_core_db.read_json`), so Japanese player names no longer need PYTHONUTF8=1.
- Metric text: round-start carry quotes the 2026-12-16 recount (74.0% vs 52.2%, 11,647 rounds).
- Skills: quick-review-report / full-review-report (punish starter check, moves named with their character), shared-core-review (queue run lock), shotokan-report specs.md (`win_vs_expected`).
- Docs: ARCHITECTURE.md, architecture diagram, metrics.md, data-model.md.

## 2026-12-15 (jump-in context, move labels)
- Jump-in context (shog's request): `jump_ins.context` / `context_gap` / `context_side`, decided frame by frame by `shared_core_antiair.jump_context`: out_of_pressure, own_pressure (gap in frames, negative = from plus), knockdown (side defender / jumper), throw (landed throw or tech), neutral; a release counts when it ends at most 12 frames (the reaction time) before the jump. Counters `jump_ins_<code>[_free|_aa]` / `jumps_in_<code>[_free|_aa]` and `*_ctx_n`; metrics `jump_faced_*_pct`, `anti_air_*_pct`, `own_jump_*_pct`, `own_jump_*_aa_pct`; analyzer report shows the context. Migration 0007; `defense_backfill.py --jumps --workers N` (jump-ins only, parallel, takes the writer lock); all sets backfilled, existing counters unchanged.
- Move labels: the analyzer's naming pass is now `shared_core_analyze.label_capture` (move list, OD, strength from inputs), shared by `analyze()`, `defense_backfill.py` and `reversal.py`; the backfill had stored raw names, so jump-in anti-air labels lost their strength ("Tensenrin" for "Tensenrin (M)", every Cannon Spike as H). Migration 0006 copies the strength from the matching hit into `jump_ins.anti_air_with` (2,188 rows). Quick-review default anti-air for Juri: Tensenrin.
- Skills: sf6-character-notes (Tensenrin is Juri's DP, shog 2026-12-15); sf6-coach-shog (counting baits: oki_after_reversal stats are not a bait count).
- Docs: ARCHITECTURE.md, architecture diagram, situations.md, metrics.md, data-model.md.

## 2026-12-15 (round starts, writer lock, guard-state throws)
- Round starts (`shotokan/roundstart.py`, ingest step `roundstart`): set_stats `rs_*` counters per player for the opening 5 s of each round: first hit, trades, net damage of the opening exchange (hits within 6 s of the first), opener repeats within a set (an opener that already landed first lands again when retried), and carry to the corner (the opening exchange leaves the victim within 0.75 squares of the wall behind them). Metrics `round_start_first_pct`, `round_start_opp_first_pct`, `round_start_net`, `opener_repeat_pct`, `round_start_carry_pct`, `round_start_cornered_pct`; `cli roundstart backfill|show`. Six focus items read them; `focus --peers` pools any item over the character's notable / 1,900+ peers; focus orders sets with a time-only played_time by their date.
- sf6.db writer lock (`shotokan/store/lock.py`, `history/sf6.db.lock`): taken automatically by writable connections, migrate, backfills, character_combos and publish auto; `cli db lock status|acquire|release` (session locks across commands with `SHOTOKAN_SESSION`); a dead process's or expired session's lock is taken over; publish auto defers while it is held.
- Migration 0005: character id 33 named Yasmine.
- Analyzer: guard states (`DRD_*`, every character's block reactions) read as "blocking"; throws out of blockstun get lens "Blocking, opened up" / situation pressure instead of "Thrown standing still". Old sets keep the old label until re-analysed.
- Reversal economy: a round-costing reversal now also requires that the attacker lost the round (rescored: 400 to 362 rows).
- Skills: shared-core-review (writer lock), capture-data reference (what `DRD_*` states are).
- Docs: ARCHITECTURE.md, architecture diagram, metrics.md.

## 2026-12-15 (capture queue sync)
- `cli.py publish` and `inbox import` sync the capture queue, so replays recorded on another PC show as recorded; ARCHITECTURE.md and diagram updated.

## 2026-12-15 (hourly publish)
- `cli.py publish auto`, an hourly data-only publish (`shotokan/publishing.py`: a fingerprint of the snapshot's inputs, defers while sf6.db is being written, notables on new sets, build + validate + upload, healthz, one log line per run, single-instance lock; `--check`, `--force`, `--combos`) and `cli.py publish prune [--dry]` (publish/out keeps the newest 3 builds plus the newest of each of the last 7 days; `cli.py publish` prunes too). Manual uploads through `cli.py publish --upload` record their fingerprint so the hourly run doesn't resend them.
- Docs: ARCHITECTURE.md (Hourly publish), architecture diagram.

## 2026-12-15 (Discord bot docs, UTF-8 output)
- Discord bot (docs): `docs/ARCHITECTURE.md` and `architecture-diagram.md` show the SHOTOKAN Discord bot as a consumer of the MCP server (no database access; keep its system prompt in step with the review wording rules).
- `cli.py` switches stdout to UTF-8 once at the start of `main()` (errors replaced), so every command prints player names outside the console codepage (e.g. a full-width @) instead of crashing; the four per-command copies are gone.
- quick-review-report: proposed tracked items stay general (a situation met against any opponent); opponent-specific patterns go in the set's lessons.

## 2026-12-15 (feedback loop, reversal economy, tick throws, throw fixes, agents, manual)
- Feedback loop: `feedback/corrections.md` (every correction to a review and where it was routed) and `feedback/focus.json` (tracked coaching fixes with baseline and target); `shotokan/focus.py` and `cli.py focus [--set KEY] [--last N] [--since] [--player] [--char] [--json]` report each item for a set, the previous 5 sets, the baseline and a status. Quick and Full reviews read corrections first and report tracked items.
- Reversal economy (`shotokan/reversal.py`, `wake_ups` table, ingest step `reversal`, `cli.py reversal backfill|calibrate|rescore|show`): every opponent wake-up valued from the attacker's side, weighting the defender's Drive and super spend (calibrated bar values in `reversal_calibration.json`, burnout cost, oki value) and the damage of baited or landed reversals. Metrics `reversal_economy`, `rev_covered_pct`, `rev_hit_pct`, `rev_bait_payoff_per`, `rev_round_costing`, `rev_after_shown_cover_pct`, `burnout_dps_*`, `live_dps_*`, `burnout_stuns`. Set winners have the better reversal economy per wake-up in 69% of 2,166 sets (obs-0076).
- Tick-throw economy (`shotokan/tickthrow.py`, ingest step `tickthrow`, `cli.py tickthrow backfill|show`): throws after a blocked light at +1 or worse, what the defender pressed and what the frame traps that follow won. Metrics `tick_throws`, `tick_throw_*`, `tt_*`, `tick_throw_economy`.
- Throw fixes: a held victim's NGS animation was read as a whiffed throw, so throws were counted as beating throw techs (`shared_core_whiffs.py` `THROWN`, move usage skips held frames; `defense_backfill.py` recomputed every set). Teched throws get their own result `teched` (`shared_core_turns`); `throw` now means a landed throw with its damage, after-block splits `thrown` / `teched` (`turns_backfill.py`, structure, reversal and tick-throw recomputed).
- Agents: `shotokan/agents.py`, `cli.py agents export|check` writes anonymized copies of the SHOTOKAN agents (recorder, reviewer, analyst, engineer, checker, researcher) with a leak scan; roles and rules in `docs/agents.md`. `codesync` now syncs new docs files.
- Manual: `shotokan/manual.py`, `cli.py manual check|build|status|tag|restore` collect the site manual from the web and tools docs, anonymize and leak-check it (a leak stops `cli.py publish`), and version it by content (at most one version a day, each file body stored once); `cli.py publish` runs `manual build`; `paths.WEB` / `paths.MANUAL`.
- Skills: quick- and full-review-report (corrections and tracked items), sf6-drive-efficiency (burnout and super insurance), sf6-coach-shog (throw timing against jabs, tick throws), sf6-character-notes (Cammy Spiral Arrow meaties, throws after 2HP), sf6-mr-band-coaching (2026-12-15 band gaps).
- Docs: ARCHITECTURE.md, architecture diagram, agents.md, metrics.md and data-model.md regenerated.

## 2026-12-14 (how strings turn out; respecting a reversal)
- Pressure and oki strings (shog's rule): per attacker, which press landed the string (`*_landed_first`: the meaty or opener; `_landed_followup`: a later strike; `_landed_throw`; `_landed_shimmy`: a hit within 45 frames after a string that ended walking back, recorded on the last row as `end_reason` `shimmy hit` with its damage), presses beaten by an invincible reversal counted apart (`*_reversal_beaten`) from other got-hits (`*_got_hit`), and damage dealt and taken beside the net (`*_damage_dealt`, `*_damage_taken`, `*_damage_per_landed`). 26 registry metrics, incl. `*_landed_pct`, `*_reversal_beaten_pct`, `*_got_hit_pct`, `*_damage_dealt_per`, `*_damage_taken_per`.
- Respecting a reversal (sf6-coach-shog Structure note #10): the analyzer lists every opponent wake-up (`wake_ups.json`, metrics only) for `oki_wakeups`, `oki_held(_pct)` and the oki right after a reversal (`oki_after_reversal_held / _baited / _beaten_again / _pressed`, `oki_after_reversal_respect_pct`, `oki_after_reversal_beaten_again_pct`).
- Review queue: the configured player's own sets get review folders named after the opponent; other players' batches stay named after the focus player.
- Docs: ARCHITECTURE.md, architecture diagram, situations.md, metrics.md.

## 2026-12-14 (perfect parries of projectiles)
- Perfect parries of projectiles get their own flag: `projectiles.perfect_parry` (1 when the parried contact had `hit_st` 0x00400000, 0 for any other contact, NULL without contact). The code is in every capture with a projectile log, not only v3.7: on 600 captures all 309 such contacts ticked the battle stats' ParryJust counter and none of the 944 regular parries did. A perfect parry keeps outcome `parried`.
- New counters `fireball_perfect_parried` / `fireballs_faced_perfect_parried` (`shared_core_projectiles.metrics`) and registry rates `fireball_perfect_parried_pct`, `fireball_faced_perfect_parry_pct` and `fireball_parry_perfect_pct` (of a player's fireball parries, the share that were perfect).
- Migration `0004_projectile_perfect_parry` fills the flag and counters for stored sets from `contact_code` (no capture reread).
- Docs: ARCHITECTURE.md, metrics.md and data-model.md regenerated, shared-core-review capture-data reference.

## 2026-12-14 (capture v3.7 check, projectile fixes)
- Capture v3.7 checked on its first 26 captures: measured fireball speeds match the contact fit within about 0.003 squares a frame (Chun-Li, Juri, Ken, Ryu, Rashid). Projectile contact codes pinned down against the battle stats and the hit log: 0x00200000 parried, 0x00400000 perfect parried, 0x00800000 counter hit, 0x01000000 punish counter (small samples; clash and armor still likely).
- `shared_core_projectiles.measured_speed` skips still frames: an object freezes where it made contact, and some stop without one (Luke's light Sand Blast travels 5 frames, then stands), so the old median over every frame read a moving fireball as almost still. Returns 0.0 for an object that never moves.
- `frame_data/projectile_speeds.json` refit on 5,991 captures. Rashid's Whirlwind Shot versions 911 / 922 / 923 are hand-set to fireball (a charged projectile; the contact fit had called them objects because the tornado hits several times). JP, M. Bison, Arjun and Ingrid moves with enough contacts now sort as object instead of unknown.
- `cli.py queue plan --zip` skips a transfer bundle's own `bundle.json` (it was read as a capture).
- `cli.py review meta` marks a ranked set that never reached 2 game wins incomplete (no winner, no grade), as `queue run` already did.
- Docs: shared-core-review capture-data reference (contact codes, measured flight).

## 2026-12-14 (backups and storage)
- Backups: `store.backup` writes a consistent copy with `VACUUM INTO`, gzipped (`<db>.bak-<date>-<label>.gz`, about a fifth of the database; safe in WAL mode). New `cli.py db restore-backup FILE` puts a backup (`.gz` or plain) back after backing up the current database and checking integrity.
- Retention: `cli.py db prune-backups [--apply]` (`store.prune_backups`) keeps every backup from the last 3 days, the last one of each day for the 7 days before that, then the last one of each week; `cli.py publish` applies it.
- `cli.py db delete-set SET_KEY` (`store.delete_set`): removes a set from every table that has a set key (e.g. a ranked set grouped wrong, to be re-ingested with other games). Backs up first; its blind prediction stays, unlinked.
- WAL mode recommended for the database (readers aren't blocked while an ingest writes); docs say `-wal` / `-shm` files are normal and the database should never be copied as a plain file.
- `findings recount`: blind prediction accuracy leaves out sets with no winner.
- Docs: ARCHITECTURE.md rule 8; shared-core-review (backups, WAL).

## 2026-12-14 (batch recorder)
- `batch_record.py`: a replay CFN reports as "No such replays found" is skipped right away and added to `batch/not_found.txt`, which later runs read and skip; such replays count with the skipped. A gzipped capture counts as already recorded, and with `--no-obs` a capture alone does. Errors from an earlier job's sequence number are ignored. The replay-close wait restarts while the Lua script is waiting out a restarted replay, and a capture saved before the close times out is kept (with a warning). The run stops after 3 IDs in a row fail to reach Search by Replay ID, instead of failing every remaining ID. `MATCH_TIMEOUT` stays at 900 s.
- Capture queue (`shotokan/intake/wanted.py`): `sync()` marks IDs in `not_found.txt` expired.
- batch-record-replays skill: the two new messages and what to do about them.

## 2026-12-14 (architecture audit)
- Audit of every script, report format and the site's API against ARCHITECTURE.md; every gap fixed:
  - Registry: `cornered_entries`, `jump_ins_blocked_opened`, `jump_ins_busy`, `lethal_missed_confirm`, `lethal_wrong_route`, `whiff_short_chances` and the rate `whiff_short_punish_pct` registered (the site showed them without entries); `whiffs` is a count. `db check` now flags a `metric_defs` table older than `metrics.py`, and `cli.py publish` refreshes it before building (the sc_* metrics had never reached the snapshot's definitions).
  - Ingest: new step `combos` rebuilds `character_combos` for the characters in the set (about 3 s; `character_combos.build()`), so combo sheets no longer wait for a publish. The ingest backs sf6.db up first (`store.backup_recent`, reusing a backup under 2 hours old).
  - Backups: every script that writes sf6.db calls `store.backup_cli(sys.argv, label)` in its `__main__` (skipped with `--dry` / `--dry-run` / `--no-backup`).
  - Players by CFN ID: `paths.player_id(con)` (CFN ID first, then name, then earlier names) in `overview_from_db.py`, `sf6db_export.py` and `quick_review_reads.py`.
  - Reports: data section `strings` (`shotokan/reports/strings.py`): pressure / oki string profile, opening sequences, first third against last third, the next string after each outcome, and the second half after early throws, per comparison group, with the same rules as the sc_* metrics.
  - `cli.py findings recount` (`shotokan/findings.py`): winners vs losers on every registry metric, spectra, higher-MR win rate, blind prediction accuracy, notables vs everyone else and per-notable consistency, for each publish's findings (replaces one-off scripts).
  - `cli.py queue plan --focus-char CHAR`: focus on whoever plays a character, for batches of many players.
  - Removed one-off leftovers (`check_page.py` and others).
- Docs: ARCHITECTURE.md (rules 3, 4, 7, 8, new modules), architecture-diagram.md (combos step), metrics.md / data-model.md regenerated; shotokan-report specs reference (strings section), shared-core-review (ingest steps).

## 2026-12-13 (structure and conditioning, string fixes)
- **Structure and Conditioning** (sf6-coach-shog Theory #2; first called Plant and Harvest, renamed everywhere): new `shared_core_structure.py` reads a set's pressure and oki strings and writes per-player `set_stats` counters for the first third of the set's strings against the last third (shimmies, throws inside pressure strings, oki strings opened with a throw, landed; sets with 6+ strings of that kind) and the second half after 2+ oki throws landed in the first half (or none). 16 Offense metrics `sc_*` in the registry; ingest step `structure`; backfill `py tools/shared_core_structure.py DB`. Set-level only (no game_stats). Notable Cammys: pressure shimmies 34% to 29%, throws in strings 8% to 12%; second-half oki lands 48% after early throws against 41%.
- Strings (`shared_core_turns.py`): one move = one press (a special's or super's later states aren't new presses); a chain, special cancel or Drive Rush cancel before the defender is free keeps the turn; frame kills (a whiff while the defender is still down, then another press within 60 frames) are kind `frame kill` and don't end oki strings; meaties use the measured block advantage; a follow-up that frame traps keeps the turn even after an even or minus button (about 520 strings had been cut there, mostly H dive kicks 0 on block at that height); a landed throw is always result `throw`. Pokes, lights and cancellables name the next move as the follow-up. Every set recomputed.
- Docs: situations.md (turn rules, frame kills, Mermaid), ARCHITECTURE.md and the diagram (structure step), metrics.md / data-model.md regenerated. Hardcoded coaching-folder paths removed from code and docs (`whiff_reach.py` defaults to `paths.REPLAYS`); `paths.py`'s example config no longer carries the player's name and CFN ID.
- Skills: sf6-coach-shog Theory #2 renamed Structure and Conditioning (set up / cash in) with a "Measured" paragraph; full-review-report and sf6-coach-dualkevin follow.

## 2026-12-13 (projectiles and fireball metrics)
- New analyzer pass `shared_core_projectiles.py`: every object in the capture's projectile log becomes one `projectiles` row: the throwing move (the object's `mMasterActId` is the owner's action ID on the frame it appears), kind (fireball / object / super / unknown), situation, distance, outcome from the object's own contact frame and `hit_st` (hit, blocked, parried, absorbed by Drive Impact / armor, clashed; jumped or whiffed without contact), the defender's first response and how early (`react_frames`, `react_gap`), the thrower's next action, who was hit first in 2 s and the net damage.
- `projectile_speeds.py` fits flight per character and action ID from every capture (distance at contact = offset + speed x frames) into `frame_data/projectile_speeds.json`; it sorts travelling fireballs from placed / attached objects and supers (sibling IDs of one move share the kind; hand fixes in the file's `overrides`). Most fireball fits are within 0.03-0.08 squares. `--cache` / `--from-cache` refit without rereading captures.
- 14 Neutral metrics: `fireballs`, `fireball_hit_pct`, `fireball_blocked_pct`, `fireball_parried_pct`, `fireball_jumped_pct`, `fireball_got_hit_pct`, `fireball_reward_per`, and the defender's side `fireballs_faced`, `fireball_faced_hit_pct` / `_jump_pct` / `_punish_pct` / `_parry_pct` / `_di_pct`, `fireball_faced_reward_per`. Only fireballs thrown while the defender was free, only games whose capture has a projectile log.
- `projectile_backfill.py` rebuilds the table and stats from the captures (2026-12-13: 76,087 objects in 5,412 games).
- Reads `projectile_pos` (capture v3.7, mods repo) for measured flight when present.
- ARCHITECTURE.md, the architecture diagram, metrics.md, data-model.md and the shared-core capture-data reference updated.

## 2026-12-13 (pokes safe on block, hand-set pokes)
- Pokes must be safe on block: a sweep (2HK) or an uncancellable medium / heavy at -10 or worse on block (wiki) is class `other`, not a poke (`shared_core_turns.UNSAFE_POKE`).
- Hand overrides per character in `frame_data/<char>.json` `poke_class` win over the rule: Cammy 5MP / 5MK / 5HK poke, 2HP other; Ken 5HK / 5MK poke. sf6-character-notes lists their pokes.
- situations.md (diagram and definitions), ARCHITECTURE.md and sf6-coach-shog updated.

## 2026-12-13 (lights and cancellable normals split from pokes)
- Neutral presses split by class (`pokes.class`): pokes are mediums and heavies that can't be cancelled; lights and cancellable normals are their own classes, with metric families `neutral_light_*` and `neutral_cancellable_*`.
- `cancel_measure.py`: measures which normals each character cancels from combo routes (Drive Rush cancel, special or super after the button) into `frame_data/<char>.json` `cancel`; `shared_core_turns.cancellable()` reads it (10+ cancels, 5%+ of follow-ups).
- situations.md, ARCHITECTURE.md, sf6-coach-shog and the capture-data reference updated; metrics.md and data-model.md regenerated.

## 2026-12-13 (pokes, pressure in medium reach, situations doc)
- Pokes: `shared_core_turns.pokes` records every ground normal pressed in neutral outside an oki or pressure string, with result, distance, reward (net damage in the next 2 s) and the follow-up after a blocked / whiffed poke. Table `pokes`; metrics `poke_hit_pct`, `poke_got_hit_pct`, `poke_whiff_pct`, `poke_reward_per`; `turns_backfill.py` fills it.
- Pressure strings only start when the attacker's longest medium (5MP / 2MP / 5MK / 2MK reach from `frame_data`) would reach as the defender leaves blockstun; further out, the blocked button is a neutral poke.
- New `docs/situations.md`: definitions and Mermaid diagrams of neutral, pokes, pressure and oki, the string rules and the hit situation label; linked from ARCHITECTURE.md, the diagram, sf6-coach-shog and the capture-data reference. metrics.md and data-model.md regenerated.

## 2026-12-13 (pressure strings, oki approach fix)
- Pressure strings: `shared_core_turns.pressure_strings` walks the attacker's string from a button blocked in neutral (or the Drive Rush / dash into it), press by press, with the same turn-end rules as oki (shared helper `_walk`). Table `pressure_strings`; metrics `pressure_frame_trap_pct`, `pressure_gapped_pct`, `pressure_frame_trap_hit_pct`, `pressure_string_damage_per`; `turns_backfill.py` fills it.
- Oki strings: a Drive Rush or dash into the next press is an `approach` row instead of ending the string; a button after a Drive Rush gets +4 and, after a Drive Rush cancel, is judged against the blocked press before it.
- sf6-coach-shog: pressure strings and the approach rule. ARCHITECTURE.md, the diagram, metrics.md and data-model.md updated.

## 2026-12-13 (oki strings, frame-aware defense, super unspent)
- New `shared_core_turns.py`: oki strings (the attacker's whole string on each wake-up, press by press; the turn ends on a blocked non-plus button or the third light; each follow-up judged as frame trap / blockstring / gapped / throw, with what came after) and after-block decisions (every exit from blockstun: the move blocked, measured and wiki advantage, plus / minus, the defender's action and result; Structure note #4). Tables `oki_strings`, `after_block`; metrics `oki_frame_trap_pct`, `oki_gapped_pct`, `oki_frame_trap_hit_pct`, `oki_string_damage_per`, `press_into_plus_pct`, `press_into_plus_hit_pct`, `press_after_minus_pct`, `press_after_minus_won_pct`. Backfill: `turns_backfill.py`.
- `lethal_check.py`: `lethal_chances.super_unspent` (the killing route spends a super, the route taken spent none) and metrics `lethal_super_unspent`, `lethal_missed_burnout`.
- sf6-coach-shog: the oki string definition; Structure note #4 points at the new stats. ARCHITECTURE.md, the diagram, metrics.md and data-model.md updated.

## 2026-12-12 (cli fix)
- cli.py: removed a local `import argparse` in `report evidence` that made `review meta` and other argparse commands fail with UnboundLocalError.

## 2026-12-12 (name scrub)
- Replaced the player's real name with "shog" everywhere in the repo (comments, docs, changelog).

## 2026-12-12 (code sync command)
- New `shotokan/codesync.py` and `cli.py code changed | sync [FILES] | check`: tool code to the tools / claude-brain repo copies with the player's details replaced, and a scan of the copies for private strings. ARCHITECTURE.md updated.

## 2026-12-12 (reversals against oki)
- sf6-coach-shog: reversals against our oki are usually a small loss unless they end the game; bait them (block or walk back, then punish) when the opponent reverses a lot or in key moments, since a punished reversal with Level 3 does about as much as five OD DPs.

## 2026-12-12 (Blanka-chan dolls; oki buttons by block advantage)
- New `shared_core_doll.py`: Blanka-chan dolls from the capture's projectile log (slot `mMasterActId` 935 / 936 / 937, likely L / M / H). One `doll_setups` row per doll: placed on a knockdown or not, trigger (Electric Thunder, super, other), the opponent's first action, Blanka's next button, outcome while it was out, damage both ways. The analyzer writes `dolls.json`, ingest stores it with `doll_*` metrics (`doll_oki`, `doll_oki_hit_pct`, `doll_oki_got_hit_pct`, `doll_oki_net_per`); `doll_backfill.py DB` rebuilds Blanka games. Schema change: `db migrate`.
- Report `oki` section: each oki button's startup and block advantage (wiki), the share of oki that's plus on block, and doll oki rows for Blanka.
- Coaching rules: oki buttons plus on block first; frame traps after plus and minus buttons (follow-up startup vs the gap); lights chain. Blanka character note on doll oki.
- ARCHITECTURE.md: character objects from the projectile log; metrics.md / data-model.md regenerated.

## 2026-12-12 (whiff punishes without throws; mr-band coaching sections)
- Whiff punishes count whiffed ground normals only. Whiffed throws get `whiff_windows.throw_kind` (`tech` = a throw tech attempt pressed out of blockstun or on wake-up, `throw` = offensive) and their own stats next to the throw stats: `tech_whiff_punishes` / `throw_tech_punish_pct` (throw techs punished, i.e. shimmy punishes), `throw_whiff_punishes` / `throw_whiff_punish_pct`, `own_tech_whiffs_punished` / `own_tech_punished_pct`. Schema change (new column; `db migrate`), then `defense_backfill.py DB` rebuilds every set from the captures.
- Analyzer report.md: whiffed throws listed apart from the button whiff punishes. `mr_band_gaps.py` prints the throw tech rows. New band-gaps files (2026-12-12) in sf6-mr-band-coaching.
- `shotokan/reports/coaching.py`: the mr-band coaching sections `neutral`, `oki`, `hardest_matchups`, `matchup`, `matchup_buttons`; `cli.py report evidence` prints them as text. shotokan-report: mr-band format saved (next MR step first).
- ARCHITECTURE.md: how to change whiff / jump-in counting and backfill; coaching sections; metrics.md and data-model.md regenerated.

## 2026-12-11 (players are their CFN ID)
- `shared_core_db.py history` reports `opp_lookup` (`cfn_id` / `name` / `not found`): a name only finds sets played under that name, so pass the CFN ID from the blind manifest.
- replay-review-prediction, shared-core-review, pull-buckler-replays: look opponents up by CFN ID first; a name only when the capture has no CFN ID.
- ARCHITECTURE.md: new rule 7, "Players are their CFN ID" (later rules renumbered; diagram reference updated).
- quick-review-report: fixed a corrupted path (`tools\archetype_calibrate.py`).

## 2026-12-11 (punish windows: Flash Kick and super recovery)
- `shared_core_analyze._same_move` now matches move parts case-insensitively and knows `MISS` (a super's blocked / whiffed recovery). Guile's Flash Kick (`SPA_SOMERSAULT_Start` -> `_End`) and SA3 (`_MISS`) closed the block punish window early, so punishes that landed were logged as misses.
- `punish_backfill.py` rerun on every set: 49 close windows changed from missed to punished.

## 2026-12-11 (capture queue)
- Capture queue: table `capture_queue` (review layer) and `cli.py wanted add | status | next | sync | drop` (`shotokan/intake/wanted.py`). IDs files added to it are tracked per replay as wanted, recorded, failed, expired or dropped; `wanted next N` writes the next N for `batch_record.py --file`.
- `batch_record.py` syncs the queue at the end of a run (where sf6.db exists). Failures from the game being on the wrong screen leave a replay wanted; "No such replays" marks it expired.
- pull-buckler-replays and batch-record-replays: queue a list with `wanted add`, record with `wanted next`; what to do when failures come seconds apart (game back at the start menu).
- ARCHITECTURE.md, diagram and data-model.md updated.

## 2026-12-10 (Drive Impact metrics, report filters, anti-air consistency)
- Drive Impact metrics in the registry (group Drive): `drive_impacts` (pressed), `drive_impact_hit_pct` (started a combo), `drive_impact_beaten_pct` (hit while in a Drive Impact), `drive_impact_net` (net damage per Drive Impact), `drive_impact_reactions` (beat the opponent's Drive Impact). Counters from hit rows (`shared_core_db.drive_impact_stats`, armor hit + follow-up combo counted once) and presses from `usage` or the Drive spent in `resources` (`drive_impact_counts`, looked up by replay ID).
- Migration `0003_drive_impact` fills every existing set and game (`cli.py db migrate`).
- Analyzer: report.md keeps every move in the usage lines (was the 30 most used, so rare moves like Drive Impact dropped off).
- `mr_band_gaps.py` prints the Drive Impact rows.
- Reports: comparison groups take `exclude_player` and `notable: false`.
- sf6-mr-band-coaching: anti-air consistency (rate in won vs lost sets) and the won vs lost "warning lights" section.

## 2026-12-10 (set start MR fix, band recount)
- `shared_core_db.mr_changes` fills `sets.opp_mr_start` (and a missing `focus_mr_start`) from game 1 for every set, not only ranked ones; a re-ingest had erased it on custom-room and casual sets, which emptied the <=1600 MR band.
- Migration `0002_set_start_mr`: refills it for existing sets (`cli.py db migrate`).
- sf6-mr-band-coaching: recount 2026-12-10 (band-gaps files), close block punish numbers after the punish fix, change log.

## 2026-12-10 (punish windows, report formats)
- sf6-mr-band-coaching: change-log note that close punish rates before the fix are too low; TODO for the band recount problem.
- Analyzer: block punish windows now follow a move into its own landing / recovery part (`_same_move`; e.g. SPA_SYORYU_START -> SPA_SYORYU_END), so punishes that hit on a DP's landing count. Before, a window ended at that change and most blocked DPs read "not punished". The window code moved into `block_punish_windows()`.
- `tools/punish_backfill.py`: recomputes punish_windows and the punish metrics for every game in a database (parallel; `--set KEY` for one set).
- Modular reports: 8 formats in `shotokan/reports` (player, mr-band, character, head-to-head, progress, session, matchups, free); comparison columns are groups (presets or filters: player, character, MR band or range, dates, ranked, opponent); new data sections `bands`, `roster`, `h2h`, `matchups`. Every build saves its spec in `reports/specs/`; `cli.py report rebuild` redoes them after a data fix.
- New skill `shotokan-report` (how to pick a format, write a spec and check it), with `specs.md` and `formats.md` references.
- ARCHITECTURE.md ("Add a report format") and the diagram updated; TODO.md checked against the code.

## 2026-12-10 (rankings feed in the docs)
- ARCHITECTURE.md and the diagram show the 12-hour Buckler rankings pull: rankings.json to the site and the local MCP volume, read by the Rankings page and the MCP tool `buckler_rankings` (outside sf6.db and the snapshot).

## 2026-12-10 (skills sync)
- Every shared skill brought up to date from the coaching folder and re-anonymized the same way (`{{PLAYER_NAME}}`-style placeholders, neutral pronouns); E.X. Dojo matchup notes stripped from `sf6-character-notes`.
- New in `skills/`: `sf6-mr-band-coaching` (with its band tables), `pull-buckler-replays`, `batch-record-replays`.
- Removed `sf6-coach-coosco` (kept local from now on; gitignored).
- `tools/shotokan/skills.py` + `cli.py skills check|export`: which skills are shared or local, the anonymized export, and a drift / leak check. ARCHITECTURE.md rule 10 and the diagram cover it.

## 2026-12-10 (architecture docs)
- `tools/docs/architecture-diagram.md`: Mermaid diagrams of the pipeline (capture PCs to site), the package (what defines what) and the sf6.db layers; linked from ARCHITECTURE.md.
- ARCHITECTURE.md rule 9: every addition updates ARCHITECTURE.md and the diagram in the same piece of work, the web repo's docs when the site sees it, and the plugin on sync.
- README.md and GETTING-STARTED.md point to `tools/docs/` and `cli.py`.

## 2026-12-10 (package fix)
- `tools/shotokan/review/` (review folder steps, ingest pipeline, queue) was left out of the last push by the `review/` ignore rule (meant for analyzer output); .gitignore now excepts it.

## 2026-12-10 (one package: store, metrics registry, intake, review pipeline, reports)
- New `tools/shotokan/` package and one command line, `tools/cli.py` (`py tools/cli.py help`); how the parts fit and the rules for changing them: `tools/docs/ARCHITECTURE.md`.
- Store: one schema (`shotokan/store/schema.sql`), a layer per table (`layers.py`), numbered migrations under `PRAGMA user_version` with a backup first (0001: stored per-set `rounds` counter). Scripts no longer CREATE / ALTER tables; they call `store.ensure()`.
- Metrics registry (`shotokan/metrics.py`, 89 metrics), copied into sf6.db `metric_defs`; counts per round, rates pooled. `mr_band_gaps.py` reads it (same numbers, clearer labels). `docs/metrics.md` and `docs/data-model.md` are generated (`cli.py docs`).
- One ingest pipeline (`shotokan/review/ingest.py STEPS`); `shared_core_db.py ingest` runs it. Review-folder steps (`review folder|manifest|predict|analyze|meta|ingest|digest|full`) and batch Quick reviews (`queue plan|run`).
- Multi-machine intake: `batch_record.py` writes `<ID>.meta.json` sidecars (machine, recording time, Buckler time and type; no results); `bundle export` / `inbox import`; sf6.db `captures` table; `captures order` for played order.
- Review layer exported to files (`db export-review` / `restore-review`; refreshed per set on ingest).
- Modular reports: `report build spec.json` (templates + data sections on the registry + hand-written blocks).

## 2026-12-10 (box libraries, recorder end-menu fix)
- Box libraries (`frame_data/<char>_boxes.json`, from box_probe.lua in Training Mode) for Manon, Kimberly, Juri, Ryu (now complete, was dummy hurtboxes only), Terry and Chun-Li, plus dummy hurtboxes for Marisa and E. Honda. The whiff step uses them when both characters have one; rerunning it moved punished whiffs that contact reach called out of reach back into reach (e.g. Ryu 138 to 69, Terry 105 to 46). Juri and Chun-Li have separate neutral- and forward-jump HK animations (ATK_8HK / ATK_9HK).
- `batch/batch_record.py`: waits up to 600 s (was 90) for the replay to close, so a replay restarted by a dropped key on the end menu can finish (see the mods repo's batch_replays.lua fix).

## 2026-12-10 (character baselines recount)
- sf6-character-notes: per-character baselines recounted over 19,890 rounds (was 2026-11-24); E. Honda, Rashid and Marisa now have real samples; Juri / Yasmine / Mai / Dee Jay Drive Rush numbers and the Cammy comparison updated.

## 2026-12-09 (Buckler rankings: slower, with backoff)
- `batch/buckler_ranking.py`: 2.5 s between pages plus up to 1 s of random jitter (was 1.5 s); a 502/504 or connection error waits 20 s then 60 s and retries; a firewall rate limit (405) waits 3 minutes once and doubles the delay; a second one stops the run. Prints a `pacing:` line (requests, retries, rate limits, seconds) and each slowdown.

## 2026-12-09 (Buckler rankings: North America)
- `batch/buckler_ranking.py`: also pulls the North America top 100 and the top 20 North American players of each character (`home_filter=2&home_category_id=5`; `--na-top`, `--na-per-char`). North America rows keep the worldwide `rank` and add `na_rank`; the slim file gains `na_overall` and `na_per_character`.

## 2026-12-09 (notables from Buckler rankings, anti-air strength, round openers)
- New `tools/flag_ranked_notables.py`: flags every player in Buckler's Master top 500 or a character's top 20 as notable (matched by CFN ID from `batch/rankings_latest.json`; safe to rerun at every publish; never removes a flag).
- sf6-coach-shog: "Pick the anti-air strength" rule. replay-review-prediction: round starts as a prediction input.

## 2026-12-09 (special strength from inputs, Blanka rolls)
- `shared_core_analyze.py`: special strengths now come from the capture's input log, not the animation name. The game reuses one animation for several strengths (every Cammy Cannon Spike plays `SPA_CANNONSPIKE_H`); checked against inputs, Spiral Arrow's name matched the button 90 of 176 times and 76 specials (Hadoken, Sonic Boom, Kikoken, Mai's fans...) had no strength in the name at all. The strength is the last new button press in the 10 frames before the special starts, for specials that come in strengths; it carries through the special's later phases and into the hit list. OD still comes from the 2-bar Drive drop. OD actions, names that carry a button (Arjun `236K_LP`), labels with their own details and unnamed moves are left alone. `SF6_NO_INPUT_STRENGTH=1` turns it off. Block advantage now resolves for specials that used to have no strength (e.g. "Hadoken (H)").
- `shared_core_analyze.py`: Blanka roll labels. `BST_ROLLING` is the real Backstep Rolling; roll loops and bounces take the name of the roll that started them (mostly Vertical Rolling), where the old labels called them Backstep Rolling.
- `shared-core-capture-data.md`: input bits rechecked (buttons on normals, directions on walking frames: 4 screen-left, 8 screen-right), special strength rules, and how to count anti-airs by strength without combo juggles.
- Combo libraries (`combos/*.json`) rebuilt with the strength labels.
- New `docs/data-collection.md`: a guide for collecting SF6 replay data, from finding replays on Buckler (100-match limit per tab, replays playable until a patch, rate limits) through recording, what a capture holds and the decoding rules and traps (units, inputs, move names and strengths, OD, damage from the recoverable cap, Drive Rush by cost, anti-air juggle filter), to storage and reprocessing, and a list of open challenges (character resources and stocks, Modern controls, unnamed moves, unmapped state, projectiles, hitboxes, data sources, intent). README links it.
- New `batch/buckler_ranking.py`: pulls Buckler's Master rankings (overall top N and top N per character) to JSON / TSV.
- `shared_core_db.py`: a player's name only follows the newest set ingested, so re-ingesting an old set no longer brings back a name the player has since changed.
- `quick_review_reads.py --set` with several sets: each set uses its own focus player (it used the first set's for the whole batch, which wrote reads, habits and spectra under the wrong player or failed the batch), and players' earlier names map to their ids (captures can carry a renamed player's old name).

## 2026-12-08 (style labels, lone fireball / Drive Impact)
- Combo libraries rebuilt with the 8 Dec BadTango (Marisa) sets.
- `lethal_check.py`: a lone fireball or a lone Drive Impact is never a missed lethal (it can't be confirmed), like a lone light or 2MK.
- `spectra.py` style labels renamed to describe rather than judge: Leaky spender → Loose spender, Spammer → Volume presser, Passive → Quiet, Gun-shy → Cautious, Parry-masher → Early parrier, Masher → Early presser, Walks into trouble → Cornered advancer, Pushed → Pushed back. Same in `shared-core-player-spectra.md`.

## 2026-12-08 (thanks, libraries)
- README: a thank-you note from .shog (AZFGC training partners, Newbie Fight Club beta testers, E.X. Dojo).
- Combo libraries rebuilt with two new reviewed sets.

## 2026-12-08 (lethal check: super routes, missed confirms)
- Lethal check offers super routes: super-ending routes rarely repeat exactly, so `combo_library.py` adds a `composed` section: each seen route without a super plus a super the character has gone into from its last move 2+ times, its damage the route's median plus the super's measured added damage (from the same combos with and without it, by combo length). `lethal_check.py` reads it.
- Super levels read for every analyzer label (`super_level()`): SA1-3, Critical Art / CA_HIT / CAA, Super Lv1 / Super 01 / Super 2_KATAYOKU / Super LV3 and "(level 2 super)". Before, the odd labels counted as needing no super, and CA_HIT / CAA skipped the 25%-life Critical Art rule (shared `CA_RE`).
- Missed lethals split (`lethal_chances.miss_kind`, set_stats `lethal_missed_confirm` / `lethal_wrong_route`): a **missed confirm** is one button (not a light or 2MK) that hit with nothing after it; a **wrong route** is a combo that went another way. A lone light, like a lone 2MK, is never a missed lethal.
- Combo libraries (`combos/*.json`) rebuilt from every reviewed set.

## 2026-12-08 (archetypes v2)
- `player_archetype.py` v2: 10+ sets per player + character; each behaviour measured against the character's and the MR band's average (band offset shrunk n / (n + 10) pools); signatures on reliable, non-overlapping behaviours (Rushdown / Observer and Counter-puncher / Wall as the two ends of one axis each; Wall drops throw techs); Grappler only for characters with a command grab, **Throw-heavy** otherwise; the label is the winner across 100 resamples of the player's sets, with a runner-up that wins 20%+ kept as `secondary` ("A / B"). Fixes forward jumps, which never matched a capture move name and were 0 for everyone.
- Set styles v2 (`quick_review_reads.py`, `archetype_calibrate.py`): Fundamentalist now comes from few whiffs per decision press and the anti-air rate (with aggression between the 30th and 60th percentile) instead of counter hits, which mostly recorded who won; Defensive is checked before Fundamentalist. Calibration adds `whiff_rate` / `aa_rate` deciles and a `fundamentals` cut.
- `shared-core-player-spectra.md`: set style and player archetype definitions for v2.

## 2026-12-08 (coaching rules: throws, pump fake)
- `sf6-coach-shog`: two new coaching rules.
    - **Explain why throws work:** when telling a player to throw more, explain both jobs of the throw: the damage, and that it makes opponents tech, challenge, backdash or jump, each beaten by a timed strike that does more than the throw. That is how the throw opens them up.
    - **Fireballs at jump range, pump fake first:** when a fireball keeps getting jumped at mid range, suggest showing its crouch (a crouching jab or a short crouch) without throwing it, to draw the jump and anti-air it.

## 2026-12-06 (thrown-victim labels)
- Thrown victims: while a character is held or thrown, the capture runs the thrower's animation IDs on them, which the victim's move table misnamed (Manon's command grab showed Cammy "in Cannon Spike"). The analyzer now looks back up to 300 frames to before the grab and reports what the victim was doing (`victim_move`, report.md "victim was"), with basic states in plain words (crouching, standing, walking forward / back, dashing forward, back dashing, jumping / landing, getting up). Earlier sets keep the old label until they are re-analyzed.

## 2026-12-05 (hitbox and hurtbox libraries)
- New `tools/box_library.py`: turns `box_probe.lua` training-mode logs into per-character box libraries, `tools/frame_data/<char>_boxes.json`: for every action ID and action frame, the hitboxes, hurtboxes and throw boxes relative to the character's centre (forward = facing), plus per move the active frames, reach, forward travel and reach from where the move started (when the probe's frames 0..active are one attempt), and the hurtbox front while active. Libraries included: Cammy, Mai, Luke (Ryu: idle and crouch hurtboxes only).
- Whiff punishes (`shared_core_whiffs.py`): when both characters have a box library, a button reaches when its hitbox front (from where it started) plus the whiffer's hurtbox front on the frame the hit would arrive covers the distance, for any press from 15 frames after the whiffed move started (a reaction) to the end of the window. A limb still out early in recovery counts, a retracted one doesn't. Other matchups keep the contact-based reach. On 42 stored Cammy / Mai / Luke sets, whiffs that were punished but called out of reach went from 36 to 3, and chances from 171 to 307.
- Box reach checked against contact distances in replays: within 0.05 units on 10 of 12 ground normals for Cammy and Mai.

## 2026-12-05 (distances in training-room squares)
- report.md states every distance in training-room squares (capture units / 2; 1.5 units = 0.75 squares): block punish windows and their close / mid cut-offs, whiff punishes and the edge step, jump-ins, neutral skips and knockdown corner distance. Stored data stays in capture units.
- Corner zone described as within 0.75 training-room squares of the wall (quick-review-report, shared-core-player-spectra).

## 2026-12-05 (README)
- README: removed the reference to E.X. Dojo.

## 2026-12-04 (walking-direction damage lenses)
- Damage lens "Walked in" split by the victim's movement just before the hit: Walked in (forward only), Hit walking back, Hit standing still, Thrown walking forward (likely a mistimed shimmy or walk-up), Thrown walking back, Thrown standing still. For throws the analyzer looks back to the frame before the grab.
- lens_backfill.py: new `--from LENS` option (with `--overwrite`, only replaces hits whose stored lens is LENS).
- Habit wording and labels for the new lenses in quick_review_reads.py, ranked_build.py, profiles_from_db.py and overview_from_db.py.

## 2026-12-04 (display names, 2MK Drive Rush numbers updated)
- shared_core_db.py: `rename DB "NAME|CFN" NEWNAME [--remove]` sets a display name that ingests keep (stored as a `display_name` player flag); the in-game names are still recorded in player_names.
- drc_breakeven.json: rerun on 3,273 2MK Drive Rush cancels (393 more, mostly Chun-Li); Chun-Li's break-even is now 64% / 100%, Cammy's 13% / 35%.

## 2026-12-04 (counter hits and punish counters from the game)
- shared_core_analyze.py: counter hits and punish counters come from the capture when it has them (capture_replay v3.6 `victim_counter`: `dm` = counter hit, `fw` = punish counter, found with a REFramework probe on 2026-12-04). Such hits carry `first_hit_type: "capture"` and skip the estimate; older captures keep the estimate (first hit at 1.15x+ base damage, punish counters from a +2 hitstun difference). On the test game (9RJHF4QJQ) the read flags found 5 punish counters the estimate called counter or clean hits, and counter hits on specials and dive kicks the estimate missed.

## 2026-12-04 (2MK Drive Rush cancel efficiency, Buckler tabs)
- 2MK Drive Rush cancel combo rate (2026-12-04): the analyzer's Drive efficiency section prints each player's 2MK Drive Rush cancels (combo / pressure / whiff), the share that became a combo, and the character's break-even rate from the new tools/drc_breakeven.json (15 characters with a cancellable 2MK; break-even at the damage a Drive bar buys for that character, and with a 1.5x Drive margin). sf6-drive-efficiency and quick-review-report read it.
- buckler_replays.py: --type custom_room and --type battle_hub read Buckler's Custom Room and Battle Hub tabs (each keeps its own last 100), like --type ranked.

## 2026-12-04 (movement spectra, style labels)
- Movement spectra (shog, 2026-12-04): shared_core_movement.py counts neutral movement in each capture (steps, direction changes, long stretches, forward / back walking, crouching, forward and back dashes, raw Drive Rushes, space gained); behavior.py adds the counts to beh_cache.json (keys mv_*). spectra.py adds five movement spectra (Footwork rhythm: Stutter-stepper / Glider; Direction: Advancer / Retreater; Neutral posture: Crouched / Upright; Gap-closing: Walks in / Dashes or rushes in; Escape: Holds ground / Back-dasher; 15+ s of neutral needed) and Press value (damage per decision press). Initiative now counts only the share of neutral exchanges started (forward walking moved to Direction). All calibrated against character averages; every set re-scored.
- Style labels: spectra.style_labels() names pairs of spectra when both lean clearly (1-2 or 4-5): Converter / Leaky spender / Banker / Hoarder, Bully / Spammer / Observer-sniper / Passive, Gambler / Grinder / Reversal gambler / Gun-shy, Parry-masher / Masher / Reader / Holder, Throw-looper / Shimmy player / Plus-frame presser / Stagger player, Herder / Walks into trouble / Controller / Pushed, Neutral skipper / Air-skipper / Rusher / Footsie player, Slippery / Fencer / Bailer / Planted; Balanced with the strongest lean when none; the tell "Rarely crouches" at Neutral posture 5. Player reads carry them as style_labels.
- shared_core_analyze.py: removed the hand-entered base-damage table (base_damage.json has the full roster and replaced it anyway); a missing base_damage.json now prints a warning, since counter hits can't be detected without it.
- shared-core-player-spectra.md: the new spectra, the Initiative change, style labels and the new reviewer-override keys.

## 2026-12-04 (coaching rules, button groupings)
- sf6-coach-shog: new coaching rules. Long-range jabs are usually feints (Footsies Handbook Element 04) and only a problem when they get the player hit. Neutral and button-economy sections check the Footsies Handbook situations against the data. Button advice explains how and why a button works, with capture evidence, and groups buttons by use case. Anti-airs are judged only on real anti-air moves (DPs, air-invincible specials, anti-air normals; pokes that catch jumps get credit but aren't failed anti-airs). Consistency comes first, then the higher-reward anti-air (usually the DP and its super cancel) from about a 40-45% anti-air rate.
- sf6-character-notes: confirmed button groupings by use case for Cammy and Ryu; Ryu notes that spaced 5MK is fine at -4 and that 5LK is a good poke but not Ryu's longest normal.

## 2026-12-03 (lethal links)
- lethal_check.py: a suggested lethal route must have links the combo's start allows. Each route needs a clean hit, a counter hit (+2), a punish counter (+4) or a Drive Rush / meaty start, from the first link's frame data, the known links and what the library has seen button > DRC > button openings land from; a hit right after a raw Drive Rush or perfect parry, or on okizeme, counts as Drive Rush / meaty. Cammy 5LP > 5HP (punish counter only) is no longer offered on counter hits. Across 766 sets: 719 missed lethals (from 741), 22 suggestions dropped and 21 swapped for a route that links.

## 2026-12-03 (spectra v2)
- Spectra v2 (Phase 2 of archetypes v2): four new spectra, Neutral (Grounded / Airborne, jumps), Offense mix (Strikes / Throws), Defense method (Blocks / Parries) and Button economy (Patient / Busy, decision presses); every spectrum except the set-only ones is scored against the player's character (spectra_calibrate.py stores character means in settings spectra_char_means); Variety now measures spread within a kind of choice (which button after blocking, which non-risky wake-up option); Composure, Adaptability and Variety are set-only. spectra_backfill.py always refreshes the computed spectra in hand-written reads.
- Set styles keep the name Fundamentalist (the player archetype is Footsies Enjoyer); quick_review_reads.py and archetype_calibrate.py.
- shared-core-player-spectra.md: the new spectra, character baselines, set-only axes, override keys and set-style naming.

## 2026-12-03 (story defaults)
- shared_core_db.py: story rows missing `scope`, `rank` or `confidence` get `set`, their written order and `Medium` at ingest, so the site's Top highs / lows can't come up empty (5 sets from 2026-12-02 had them blank; fixed in the data too).

## 2026-12-03 (capture extras)
- capture_extras.py (new): per-press outcomes (press_outcomes) and fireball Drive Rushes (fireball_rushes) stored in sf6.db from the captures, incremental (capture_extras_done), so the site and its MCP server can use them without the captures. Runs for the set at every ingest (shared_core_db.py); --all backfills.

## 2026-12-03 (player archetypes)
- player_archetype.py (new): one archetype per player per character from 5+ sets (Rushdown, Footsies Enjoyer, Space controller, Counter-puncher, Observer, Wall, Maniac, Zoner, Grappler, Balanced), each behaviour measured against the character's own average; table player_archetypes, reviewer's call in player_archetype_override (--override). Runs at every ingest (shared_core_db.py).
- Set styles: the per-set read's Fundamentalist is now Footsies Enjoyer (quick_review_reads.py, archetype_calibrate.py).
- shared-core-player-spectra.md: set styles vs player archetypes, the override command, and Composure / Adaptability read per set.

## 2026-12-03 (REFramework link)
- batch/README: step 1 links REFramework for SF6 on Nexus Mods (https://www.nexusmods.com/streetfighter6/mods/73).

## 2026-12-02 (stuns and wall splats at the wall)
- character_combos.py: stun and wall-splat Drive Impact combos are one list (`at_wall`), with no midscreen / corner split: a stun needs a wall splat with no Drive left.

## 2026-12-02 (stuns, Drive Impact section, DRC links)
- capture_replay.lua (claude-brain mods): records `dizzy` per player (the game's stun flag, piyo_now_flag).
- shared_core_analyze.py / shared_core_db.py / combo_routes_backfill.py: combo_routes.stun, the victim dizzy at the first hit (the dizzy flag, or in older captures the dizzy-loop action 353 after the 293 / 294 guard break); stun_backfill.py fills it.
- combo_efficiency.py: rows carry `stun` and `victim_state`.
- character_combos.py: a `drive_impact` section (after a stun / crumple / wall splat / other Drive Impact hits), kept out of the main and jump-in lists; button > DRC > button openings need what they've been landed on (DRC_REQ: natural only with clean-hit uses), e.g. Cammy 5LK > DRC > 5MP needs a counter hit.

## 2026-12-02 (jump-in combos)
- character_combos.py: combos that start with a jump attack (jump normals, air specials such as dive kicks) get their own `jump` section (most-used lists and the lethal grid, with jump buttons as light / medium / heavy starters) and stay out of the main lists; lethal_source keeps jump-ins (flagged `jump`).

## 2026-12-02 (lethal: spend everything)
- character_combos.py: `lethal` is now a grid of super level (SA1, SA2, SA3 / CA) x Drive spend (2 DRCs, 5 Drive, 6 Drive): the most damaging route from a light, a medium and a heavy ground normal, with normal-hit and punish-counter damage; routes needing a punish counter or Drive Rush are tagged, counter-hit-only routes left out; corner entries only when they beat midscreen. Same grid for the install and flame stock sections. The earlier per-budget tables are kept as `lethal_budget` for reports.

## 2026-12-02 (most-used combos, install routes)
- shared_core_analyze.py / shared_core_db.py / combo_routes_backfill.py: combo_routes.install, the attacker's level 2 install or mode (capture buff = style_timer) running at the first hit; install_backfill.py fills it from the captures.
- combo_efficiency.py: rows carry `install`.
- character_combos.py: `common` lists for the site: per position (midscreen / corner only) and category (clean hit, counter hit, punish counter / Drive Rush), the 5 most-used starters and their 2-3 most-used routes (3+ hits, 2+ uses, first link workable), special L / M / H starters merged, a crouch-safe route added when everything shown is standing only. Install combos get their own `install` section (common + lethal) and stay out of the main lists; Mai's stock section gets `common` too. Lethal building moved into lethal_from(). Efficiency data is still built for reports.

## 2026-12-02 (flame stock routes apart)
- character_combos.py: routes that spend Mai's flame stocks (Homura) go in their own `stocks` section (efficient and lethal, midscreen and corner only), shown only when they beat the starter's best route without stocks; lethal stock rows are split by stock count and each extra stock has to add damage. The main tables use routes without stocks. Rows carry `stocks`. Built to take other character states (Denjin, drinks, poison...) once captured.

## 2026-12-02 (corner only routes, lethal rows)
- character_combos.py: corner tables keep only routes that differ from the same starter's midscreen route (efficient, Drive Rush) or, for lethal, do more damage than the midscreen route in the same budget and super row. Lethal rows keep the most damaging route per starter for each budget (not the cheapest); a counter-hit or punish-counter route is dropped when a clean-hit route in the same row does as much on that hit.

## 2026-12-02 (crouch alternatives, corner-only out of midscreen)
- character_combos.py: when a starter's best route is standing only, its best route that also works on crouchers is listed too (`crouch_alt`); rows are split by standing-only, so a starter that forces stand gets its own row; corner-only routes never show in midscreen or own-corner tables.

## 2026-12-02 (standing only from the wiki)
- frame_data/<char>.json: new `stand` table for all 32 characters from the wiki Notes: moves that whiff on crouching opponents (`whiffs_crouch`, and `whiffs_crouch_partly` when only some active frames or a later hit do) and moves that force stand on hit (`forces_stand`). Mai gets the Ryuuenbu alias.
- combo_efficiency.py: `standing_only` is worked out per route: a move that whiffs on crouchers with nothing earlier in the route forcing stand (replaces the hand-written STANDING list; Mai 5HK doesn't whiff on crouchers, H Ryuuenbu does; Cammy 2HP > 4HK works on crouchers). New helpers `step_input` (route step -> wiki input) and `frame_file`.

## 2026-12-02 (corner-only enders)
- character_combos.py: CORNER_ONLY marks enders that need the opponent at the wall (Cammy 4HK > Spiral Arrow (L) > Cannon Spike); routes with one are tagged `corner_only`, kept in midscreen tables only when they reached the wall in half or more of their uses, and left out of the midscreen lethal tables.

## 2026-12-02 (Drive Rush combos)
- character_combos.py: new `drive_rush` section, the best button > DRC route per starter (one DRC, no super or OD; often the easiest combo to land), pooled over every use with counter-hit uses converted back to clean-hit damage, and `vs_free` against the best meterless route. Routes with a DRC after a normal the wiki lists as not special-cancelable (e.g. Cammy 5HK) are dropped as analyzer mislabels.

## 2026-12-02 (game version)
- buckler_replays.py: the --json battle log keeps each replay's `battle_version` (Buckler's battle/balance version, e.g. 20005000).
- shared_core_db.py: games get `battle_version`, filled at ingest from META `battle_versions`, else the saved battle logs (batch/*_replays.json), else the game's earlier value; lets stats be split by patch.

## 2026-12-02 (lethal start types, per-character Drive value)
- character_combos.py: lethal routes come from clean hits, counter hits and punish counters, split by what the start needs (clean-hit, counter-hit or punish counter / Drive Rush starts, from the first link's frame data); clean-hit routes also carry their counter / punish-counter damage, using +20% of the starter's wiki damage (sf6.db: identical routes do 1.2x on both). Efficient routes fall back to 2 uses, then 1, when a starter has none with 3 (flagged few_uses).
- combo_efficiency.py: Drive and super are priced per character (each character's own fit, blended toward the all-character value by sample size; calibration per_char); MIN_USES is a setting.

## 2026-12-02 (character combo sheets)
- character_combos.py (new): per-character combo sheets for the site's Characters section, written to sf6.db `character_combos`: the most efficient route per common starter by position and start condition (clean hit, counter hit, punish counter / Drive Rush), side-switch utility routes, and lethal routes by Drive budget with and without super; starters that share a route are grouped.

## 2026-12-02 (combo libraries rebuilt)
- combos/*.json: rebuilt from sf6.db after 42 more reviewed sets (Enzo's Luke, Sagat and Arjun among them); 29 of 32 libraries changed.

## 2026-12-02 (combo link check from wiki frame data)
- frame_data/<char>.json: new `hit` table for all 32 characters (wiki startup, hit advantage, knockdown, cancel for ground normals; pulled 2026-12-01).
- combo_efficiency.py: `link_need` checks each route's first link: hit advantage at least the next button's startup is natural, 1-2 frames short needs a counter hit, 3-4 a punish counter or Drive Rush. Chains, target combos and special / super cancels count as natural. REQUIRES still holds hand overrides.

## 2026-12-01 (Mai 2MP link)
- combo_efficiency.py: Mai 2MP > 5HP needs a punish counter, meaty or Drive Rush 2MP (2MP is +5 on hit).

## 2026-12-01 (combo utility flags)
- shared_core_analyze.py: combos also store `side_switch` (the players swapped sides); `carry_backfill.py` fills it.
- combo_efficiency.py: a third position, "own corner" (the attacker within 2.5 of their own wall), so corner-escape routes are ranked where they matter; route rows carry `side_switch` (% of uses) and `low_starter` (2LK / 2MK / 2HK): utility the score doesn't measure, flagged instead (a low hits players who stand or walk back).

## 2026-12-01 (combo carry and efficiency; command grabs are throws)
- shared_core_analyze.py: each combo stores `back_dist_start` / `back_dist_end` (the victim's distance to the wall behind them, away from the attacker) and `carry` (start minus end). `corner_dist` measures to the nearest wall, so a combo that switched sides read as negative carry. New sf6.db combo_routes columns (added on connect); `carry_backfill.py DB` fills them for older sets by re-running the analyzer.
- combo_efficiency.py (new): scores every non-lethal combo on damage, corner carry and oki in damage-equivalents calibrated from sf6.db (Drive bar, super bar, position and knockdown values), charges the Drive and super spent, and builds a route table per character, start condition (natural clean hit, counter hit, punish counter, Drive Rush / meaty, jump-in), position and route, with each route's requirement (weakest condition it works from, plus known links) and a standing-only flag, and `spend_eff` against the best meterless route. Routes need 3+ hits (DR / DRC steps don't count): 2-hit routes are often dropped combos.
- shared_core_analyze.py: a hit whose victim is held (state HOLD) counts as a throw (`is_grab_hold`): Screw Piledriver, Siberian Express, Bolshoi Storm Buster, Power Bomb and other command grabs were filed as clean hits. Counter-throws and cinematic strike supers stay as they were.
- lens_backfill.py `--overwrite`: also updates `hit_kind` to throw for command grabs and recounts the `throws` stat.

## 2026-12-01 (story rows)
- full-review-report: the `story` dataset spells out the fields the set page needs (`scope`, `rank`, `confidence`, `change`) and the allowed categories (Neutral, Offense, Defense, Resources, Player reads / profile). Full reviews from 2026-11-30 on were written without them, so Top highs / Top lows and All findings by category came up empty for those sets.

## 2026-12-01 (neutral skips, Critical Art in the lethal check, Mai stock fix)
- Neutral skips (new): shared_core_antiair.py `NEUTRAL_SKIP` lists moves that cover the distance in one go and skip footsies (Yoga Teleport, Dragonlash Kick, Quick Spin Knuckle, Hooligan Combination, Demon Raid, Somersault Skull Diver, Kill Rush). A jump that turns into an air teleport is no longer a jump-in. shared_core_analyze.py gives hits set up by one (within 1.5 s, nothing in between) the lens "Neutral skip" and lists every use in report.md ("Neutral skips": hit / blocked / punished / nothing). The new lens is mapped in quick_review_reads.py, ranked_build.py, sf6db_export.py, overview_from_db.py, profiles_from_db.py and the sf6-review-dashboard lens list.
- lens_backfill.py: `--overwrite` re-reads games and replaces lenses that changed (not only missing ones).
- Lethal check: routes labelled "Critical Art" (not only "CA") are recognised; combo_library.py now charges them 3 super bars (they were free). Critical Art routes are offered only when the attacker was at 25% life or less (2,500) before the combo: the analyzer stores `attacker_hp_before` (combo_routes, added to existing databases on the next connect); attacker_hp_backfill.py (new) fills it for older sets. combo_routes_backfill.py writes the new column. Libraries rebuilt.
- mai_stocks.py: `is_powered(a, prev, state)` needs the action state SPECIAL; the same IDs show up as HOLD when Mai is grabbed (1018-1021, 1057-1061), which were counted as powered uses at 0 stocks. 829 powered uses on 343 Mai sides, none at 0 stocks.

## 2026-12-01 (Mai flame stocks: fixes)
- mai_stocks.py: an OD fan not straight after another fan now costs a stock (956 no longer resets the move). Added the missing powered IDs: Ryuuenjin 1058 / 1060 (powered starts mirror the plain 1047-1051) and Shinobi Bachi 1018 / 1019 / 1021. 1056 > 1058 / 1060 is a plain Ryuuenjin. New `is_powered(a, prev)`. 826 powered uses on 338 Mai sides, 2 at 0 stocks (unexplained).
- shared_core_analyze.py: "(Homura)" tags use `is_powered`; `stocks_before` is read before an opening special, so a combo that starts with a powered special counts its own stock.
- combos/mai.json rebuilt.

## 2026-12-01 (Mai flame stocks)
- mai_stocks.py (new): Mai's flame stocks (Homura) per frame from action IDs. SA1 sets 5 on hit or whiff (not on block or when punished), each powered special costs 1, stocks reset each round. Checked on 333 Mai captures (no powered special at 0 stocks).
- shared_core_analyze.py: powered specials are tagged "(Homura)" in combo routes; each combo stores `stocks_before` for Mai.
- shared_core_db.py: `combo_routes.stocks_before` (added to existing databases on the next connect). combo_routes_backfill.py writes it.
- combo_library.py: each route carries `stocks` (how many flame stocks it uses); libraries rebuilt.
- lethal_check.py: a route that uses stocks is only offered when Mai had that many.
- TODO: Mai's flame stocks marked done.

## 2026-11-30 (route oki, TODO)
- combo_library.py: each route carries `oki` (median frame advantage it leaves when it doesn't kill, range, count, usual knockdown, from `hits.kd_adv`); libraries rebuilt.
- lethal_check.py: `lethal_chances.lethal_route_oki` (added to existing databases on the next run).
- TODO: 8x-speed replay capture; Mai's flame stocks aren't captured.

## 2026-11-30 (TODO: first-action window)
- TODO: revisit the 30-frame window behind "first action after blocking / on wake-up".

## 2026-11-30 (docs: combo routes, lethal check, burnouts)
- README: combo routes, route libraries and the lethal check; the burnout and routes backfills.
- shared-core-review: burnout rule (killing super, end of game) and the lethals rule; `shared-core-capture-data.md`: the per-combo route fields and the burnout rule.
- TODO: lethal check follow-ups (Critical Art routes, raw move codes).

## 2026-11-30 (lethal check)
- New `lethal_check.py` (also run at ingest): for each combo, the cheapest route from the character's library (`tools/combos/<char>.json`) that would have killed with the attacker's Drive, super, position and range at the first hit. Writes table `lethal_chances` (missed lethals with the route that would have killed, confidence 'seen killing' or 'likely') and set_stats `lethal_chances` / `lethals_converted`. A lone cancelable 2MK isn't counted; Critical Art routes are left out.
- `combo_routes.dist_start` (players' distance at the first hit); the libraries record each route's `max_dist`, and the lethal check only offers routes inside that range.
- quick-review-report: report "lethals converted N of M" and each missed lethal.
- `tools/combos/*.json` rebuilt with `max_dist`.

## 2026-11-30 (combo libraries)
- Combo routes keep a move only if one of the combo's hits lands during it (moves that whiffed inside the combo window are dropped); a Drive Rush after the last hit is dropped. `combo_library.py --all` builds every character.
- New `tools/combos/<char>.json`: route libraries for 32 characters (34,648 combos), built with `combo_library.py DB --all` and kept in sync with each rebuild.

## 2026-11-30 (burnouts, combo routes)
- Analyzer: a burnout still running when the capture ends is now recorded (it was dropped before, so many burnouts in a game's last round went uncounted).
- Analyzer: the lethal-burnout rule counts a super's cinematic hold (HOLD) as still in the combo and waits up to 15 s, so combos ending in a super that killed are no longer counted as burnouts.
- Analyzer + `shared_core_db.py`: new `combo_routes` table, one row per combo: the route (DR = 1-bar Drive Rush from a Drive Parry, DRC = Drive Rush cancel, "DRC (burnout)" when it drains the gauge), Drive and super before, the victim's life before and after, whether it killed, and the starting corner distance.
- New `burnout_backfill.py` (adds missed end-of-game burnouts; `--relabel` re-judges existing ones with the new lethal rule), `combo_routes_backfill.py` (routes for sets ingested earlier) and `combo_library.py` (builds `tools/combos/<char>.json`, a per-character route library with the Drive and super each route needs, for missed-lethal checks).

## 2026-11-30 (jump shimmy)
- `sf6-coach-shog`: **jump shimmy**, a jump-in over the defender's throw tech (often on wake-up) that counter-hits the whiffed tech; its risk is the anti-air from a defender who doesn't tech. Reviews call it a jump shimmy, and the answer to a shown one is to stop teching in that spot and anti-air.

## 2026-11-30 (move names, character spellings)
- `shared_core_analyze.py`: names for moves that still read as raw codes, from the SuperCombo Data pages matched to each code by its inputs: E. Honda (Sumo Headbutt, Hundred Hand Slap, Sumo Smash, Oicho Throw, Teppo Triple Slap, Taiho Cannon Lift, Neko Damashi, Sumo Spirit, SA2 / SA3), Zangief (Screw Piledriver, Siberian Express, Russian Suplex, Borscht Dynamite, Double Lariat, Tundra Storm, all three supers), Lily (Condor Spire / Wind / Dive, Tomahawk Buster with their wind versions, all three supers), C. Viper (Seismic Hammer, Burn Kick), Chun-Li (Hazanshu, Tensho Kicks, Hundred Lightning Kicks, Serenity Stream follow-ups, all three supers), Ed (Psycho Uppercut, Psycho Blitz, Psycho Shoot, Kill Rush, all three supers), Kimberly (Vagabond Edge, Bushin Senpukyaku, Sprint follow-ups, Spray can), Marisa (Gladius, Scutum, Dimachaerus), Guile (all three supers) and all of Yasmine's specials and supers. JP and Manon names from 2026-11-29 are included.
- `shared_core_analyze.py`: specials without the `SPA_` prefix read `_Ex` as OD (E. Honda's OD moves lost the tag).
- `shared_core_db.py`: `char_key()` maps any spelling of a character's name (Buckler's "Edmond Honda", "A.K.I.", "C. Viper", "M. Bison") to the one sf6.db stores; `history` uses it for `--opp-char` / `--my-char`, so pre-set history no longer misses matchups.
- Sets already in a database keep their old labels until relabelled (`relabel_moves.py`, or re-run the analyzer on them).

## 2026-11-28 (Buckler Ranked tab, UTF-8 IDs files)
- `batch/buckler_replays.py`: `--type ranked` alone reads Buckler's Ranked tab (`battlelog/rank.json`), which keeps its own last 100 ranked matches, so ranked games behind a run of custom-room games are still found. Other types still filter the all-matches log.
- `batch/batch_record.py`: reads the IDs file as UTF-8 (BOM allowed); player names in Japanese or other scripts in the comments used to stop the run.

## 2026-11-28 (short whiffs)
- `shared_core_whiffs.py`: each whiff records `in_reach` (any of the punisher's ground normals reaches, whatever the recovery window); `whiff_windows.in_reach` column.
- `shared_core_db.py`: new set_stats / game_stats `whiff_short_chances` (the opponent's whiffs under 15 frames of recovery, in reach of this player: too quick to react to reliably) and `whiff_short_punishes` (how many this player converted, by spacing traps or pre-pressed buttons).
- `defense_backfill.py` fills them for sets already in the database.

## 2026-11-28 (lenses for both players)
- `shared_core_analyze.py`: the damage lens (Walked in, Counter-hit at mid range, ...) is kept on every hit, not only on hits the focus player took, so both players get damage-taken-by-lens shares.
- New `lens_backfill.py DB [--set KEY]`: fills the missing lenses for sets already in the database from their captures and rebuilds both players' `taken_share` / `taken_dmg` / `taken_situation_share` in set_stats and game_stats.

## 2026-11-28 (E. Honda note, admin flag)
- `sf6-character-notes`: new E. Honda note: with an air throw, air-throw the Butt Slam rather than DP it.
- `shared_core_db.py flag`: `admin` (the site admin) is a flag in use; the site shows it first as a "Boss Hog" badge with a pig face.

## 2026-11-27 (jump-ins and anti-air rate)
- New analyzer step `shared_core_antiair.py`: every forward or neutral jump at the opponent, ended as anti-air, air-to-air, trade, parried, landing punished, hit, blocked (with whether the defender was opened up within 2 s) or empty, and whether the defender was **free** to anti-air it (walking, standing or crouching between a 12-frame reaction and 5 frames before it arrived) or **busy** (own move or recovery, blockstun, hitstun, knockdown). Anti-air rate = anti-aired / jump-ins they were free for; jump-ins taken while busy aren't failures. Writes `jump_ins.json` and a "Jump-ins" section in report.md.
- `shared_core_db.py`: new `jump_ins` table; `defense_metrics()` puts the whiff-punish and jump-in totals into set_stats / game_stats (`jump_ins_free`, `jump_ins_anti_aired`, `jump_ins_stopped`, `jump_ins_hit`, `jump_ins_blocked`, `jump_ins_busy`, ...).
- New `defense_backfill.py DB [--set KEY]`: fills whiff punishes and jump-ins for sets already in the database from their captures, without re-ingesting.
- quick-review-report: jump-ins and the anti-air rate among the numbers to pull.
- `shared_core_whiffs.py`: a whiff-punish chance is now strict (15+ frames, punisher free, in reach) even when the whiff was punished, so whiff_punishes / whiff_chances is a real rate; punishes outside a chance keep their reason and are still listed in report.md.

## 2026-11-27 (whiff punishes)
- New analyzer step `shared_core_whiffs.py` (run by `shared_core_analyze.py`): every whiffed ground normal or throw, its recovery window (wiki startup + active, until the capture's committed frames end), the distance between the players, and whether the other player punished it. A chance needs a window of at least 15 frames (lights can't be whiff punished on reaction), the punisher free (walking, standing, crouching, dashing) and in reach of one of their ground normals; otherwise the reason is recorded (short window, edge of reach = a 0.3 step forward needed, out of reach, busy). Writes `whiffs.json` and a "Whiff punishes" section in report.md.
- `shared_core_db.py`: new `whiff_windows` table; set_stats / game_stats `whiff_chances`, `whiff_punishes`, `whiffs`, `whiffs_punished`.
- `frame_data/<char>.json`: `frames` (wiki startup / active / recovery for ground normals and throws, all 32 characters) and `reach` / `reach_vs_move` (90th percentile contact distance per button, measured from the captures by the new `whiff_reach.py`; `reach_vs_move` counts only hits on an attacking opponent, as in a whiff punish).
- quick-review-report and full-review-report: whiff punishes among the numbers to pull and the Full review checks. sf6-coach-shog: Structure note #2 rule 5, whiff punishes need a 15-frame window.

## 2026-11-27 (lean tags)
- Generated reads' **lean** is up to two number-free tags for where the player stands out against the pool (top or bottom 20%): Drive Rush pressure / rarely Drive Rushes, presses on defense / holds block, jumps a lot for the character / stays grounded, counter-pokes and punishes, throw-heavy, anti-airs a lot, Drive Parry-heavy. It was mostly "no strong lean" or "presses early after blocking", with counts inside the text so the same style never matched. `archetype_calibrate.py` calibrates throws, anti-airs and Drive Parries per round for it.

## 2026-11-27 (Cash-in spectrum, Adaptability redefined)
- `spectra.py`: **Adaptability** redefined: the move that did the most damage to the player in the first half of the set's rounds (2,500+), and its damage per round in the second half as a share of the first; lower is elastic. Winners now score more elastic than losers (53% higher, 29% lower); the old measure pointed the other way and sat at 3 in 38% of sets. Same internal key (`elasticity`), so overrides still apply.
- New tenth spectrum **Cash-in** (Speculative ↔ Cashes in, key `cashin`): the share of Drive and super spent that went into combos that landed. The set winner scores higher in 68% of sets, lower in 17%.
- Both axes calibrated with `spectra_calibrate.py DB --axes elasticity,cashin`.
- `quick_review_reads.py`: generated counter-notes separate their points with semicolons.
- README table and the spectra reference updated (ten spectra).
- full-review-report: story polarity must be exactly `Worked well` or `To improve` (the site's Top highs / Top lows read those words).

## 2026-11-27 (Space spectrum, archetype calibration)
- `spectra.py`: ninth axis **Space** (Gives ground ↔ Takes ground): share of live time cornering the opponent minus share cornered, read from `corner_time` (needs at least a minute of live play). The set winner scores higher in about 3 of 4 sets. Own labels (Gives ground, Leans to giving ground, Even, Leans to taking ground, Takes ground).
- `spectra_calibrate.py --axes space`: recalibrate only the named axes; the others keep their cut points.
- New `archetype_calibrate.py`: the generated (Quick) archetype reads use pool-calibrated cut points instead of fixed per-set totals. Per round: pressing after blocking / on wake-up, Drive Rush pressure, forward jumps vs the character's pool average, counter hits + punish counters. Aggressive = aggression in the pool's top 30%, Fundamentalist = counter hits in the top 30% with aggression below the 60th percentile, Defensive = bottom 30%, Balanced = the rest. It stores `archetype_cuts` and rewrites every Quick set's read (Full reads are kept). On the author's data the pool now splits about evenly (was 56% Aggressive, 3% Fundamentalist).
- shared-core-player-spectra reference and quick-review-report: the Space axis and the archetype rule.

## 2026-11-27 (jumping out of a throw)
- sf6-coach-shog: jumping out of a throw is a read, never a reaction. A held wake-up jump always beats a meaty throw; when a throw loop rarely gets jumped, look at what the jump cost the defender, not at the throw's timing.

## 2026-11-27 (skills synced)
- sf6-character-notes: A.K.I. has only light (52f) and OD (44f) fireballs, so light / heavy fireball rules don't apply; Sinister Slide follow-ups named (Venomous Fang = fireball skip, Heel Strike = kicks, Entrapment = command grab, stance cancel) and a rule to name the ending whenever a review suggests it.
- sf6-fgc-glossary: Homura (Japanese players' name for Mai's SA1 flame stocks).
- quick-review-report: corner time among the numbers to pull.
- shared-core-review: several sets in one session get one manifest at a time; the number of games is a hint; predictions written after a result was seen are marked "(known: ...)".

## 2026-11-27 (corner time, batch progress bar)
- New `tools/corner_time.py`: seconds each player spends cornered per round (within 1.5 of the wall, opponent on the inner side, live play only), times cornered and the longest stretch. The analyzer writes `corner.json` and a `corner R…` line per round in report.md; ingest stores a `corner_time` table and `active_frames` / `cornered_frames` / `cornering_frames` / `cornered_entries` in `set_stats` and `game_stats`. `--backfill DB` fills sets already in the database (captures found through `paths.find_capture`; local captures without player names are matched by side).
- `batch/batch_record.py`: a progress bar after each replay (done / total, ok / skipped / failed, elapsed and time left), the queue size at the start and a `--- n/total` line per replay.
- README: corner time, the flags in use (`azfgc`, country codes), what `DRD_` and `HOLD` victim states mean. batch README: the progress output.

## 2026-11-26 (notable players, excluded sets)
- `shared_core_db.py`:
    - New `player_flags` table and `flag` / `flags` commands, to mark notable / pro players (default flag `notable`).
    - New `sets.excluded` and an `exclude` command: a set stays in the database but is left out of `history` (prediction history) and the published site. META `excluded` sets it at ingest, and it's kept on re-ingest.
- shared-core-review: a set whose rounds open with about 30 s of warm-up is a 1v1me betting match. Ask before reviewing it, and ingest it with `excluded: "1v1me"`.
- README: the database extras and the fireball Drive Rush tool. TODO: apply `excluded` in the remaining tools.

## 2026-11-26 (reviewed date)
- `shared_core_db.py`: new `sets.reviewed_at`, the time a set was first reviewed. It's set on the first ingest and kept on re-ingest (unlike `ingested_at`), or taken from META `reviewed_at`. Existing databases are backfilled from `ingested_at` (else 2026-11-26) when they're opened. SHOTOKAN Web sorts its latest reviewed sets by it.
- TODO: MR-range trends now on the site's Stats by MR page; prediction numbers refreshed; A.K.I., Jamie, Alex and Elena move names done.

## 2026-11-26 (wiki move names, fireball Drive Rush, A.K.I. notes)
- Move names checked against the SuperCombo move lists and matched to each capture's inputs, in `shared_core_analyze.py`. A.K.I. had three wrong labels. 2PP is Sinister Slide (was "Snake Step (Akidako)"), with its follow-ups Venomous Fang, Heel Strike and Entrapment (grab). 236K is Snake Step (was "Cruel Fate (Jakeiko)"), and 214K is Cruel Fate. Also named: Orchid Spring, Toxic Wreath, Nightshade Chaser, j.2HP Gong Fu, and SA1-SA3. Jamie: Swagger Step, Arrow Kick, Luminous Dive Kick, Tenshin, Bakkai, The Devil Inside. Alex: Flash Axe / Chop, Power Bomb (attempt / hit), Prowler Stance and its follow-ups, held 5HK / 5HP, j.2HP. Elena: Scratch Wheel, Spinning Scythe, Rhino Horn, the Lynx Song family, Moon Glider, SA1-SA3. Earlier in the day: more supers / specials for A.K.I., C. Viper, Dhalsim, Yasmine, Alex, Ingrid, Chun-Li and Kimberly, and bare `DRIVE_RUSH` counted as Drive Rush (Chun-Li, C. Viper). Use `relabel_moves.py` / `relabel_resolve.py` to bring an existing database up to date.
- `frame_data`: block-advantage aliases for Arrow Kick, Air Knee Smash and Scratch Wheel.
- New `full_review_fireball_drive_rush.py`: fireball Drive Rush value per character and player (damage either way in the next 30 frames, Drive cost, what the first button met, the mixup after a blocked button, round win rates when it netted positive or negative), with raw Drive Rush as the comparison.
- `shared_core_db.py ingest`: META `incomplete: true` stores no winner (a ranked FT2 left at 1-0 or 1-1).
- `profiles_from_db.py`: Entrapment label.
- Skills: full-review-report lists `sf6-fireball-101-exdojo` and `sf6-replay-feedback` (both local-only) and their checks. sf6-character-notes adds an A.K.I. section from a high-level vs intermediate comparison: throw loops and shimmies, fireball volume, pressure Drive Rush, Sinister Slide / Entrapment, weaknesses and per-round baselines.

## 2026-11-25 (MR changes and odds)
- MR per game, from sfbuff's formula (github.com/alanoliveira/sfbuff, `app/models/master_rating_calculator.rb`: Elo with K = 16). `shared_core_db.py` stores `games.p1/p2_mr_change` (observed from the same player's MR in the set's next game, calculated for a set's last game) with `mr_change_source`, and `sets.opp_mr_start`, `focus_mr_end`, `opp_mr_end`; ingest fills them and warns when an observed change disagrees with the formula (usually games stored out of played order). New commands `mr DB [SETKEY ...]` (backfill) and `odds DB MY_MR OPP_MR`. On the author's database the formula matched the next game's MR in 314 of 316 game sides; the other two were one set stored in the wrong order.
- `shared_core_blind_manifest.py` adds `mr_odds` when both players have an MR: each player's MR at stake (win / loss) and game, FT2 and FT3 win chances. Every game has 16 MR at stake, so the MR a player would lose is 16 x their game win chance. replay-review-prediction says to start from it and how far to trust it (small gaps played like coin flips; bigger gaps favoured the higher MR more than the formula says).
- `buckler_replays.py --raw FILE` saves Buckler's raw pageProps for each page fetched, to look for fields the script doesn't read yet. (Checked 2026-11-25: neither the battle log nor the Master ranking page says which ranked phase is current.)

## 2026-11-25 (move names, same-day history)
- Move names for Akuma, Sagat and Ingrid in `shared_core_analyze.py`, checked against SuperCombo: Akuma's Gou Shoryuken (was labelled "Rising Uppercut"), Gou Hadoken, Zanku Hadoken, Adamant Flame, Demon Raid and its follow-ups, Tatsumaki Zanku-Kyaku, Ashura Senku / Oboro Throw, his supers and the alternate Critical Art Shun Goku Satsu (Raging Demon); Sagat's Low / High Tiger Shot, Tiger Uppercut, Tiger Knee Crush, Tiger Nexus, SA1-SA3 and target combos; Ingrid's Sun Shot, Sun Rise, Sun Flare / Solar Burst, Vanishing Sun, SA1-SA3 and target combos. Ingrid's `22P_DAGEKI` / `22P_Tama` are read as Sun Veil (her counter) catching a strike / projectile: inferred, the wiki lists no 22P. A few guesses are marked in the code comments.
- `frame_data`: block-advantage aliases for Adamant Flame, Tatsumaki Zanku-Kyaku, Tiger Knee Crush, Tiger Nexus, Sun Rise, Sun Shot, Sun Flare and Juri's Tensenrin.
- `shared_core_db.py history`: same-day sets now count as earlier by their first game's played time (to the minute), not their ingest time; `--before` accepts a `T` or a space; same-day sets are sorted in played order, so the recent-habits list picks the right sets. Before this, earlier sets from the same day were always left out of a prediction's history.
- `quick_review_reads.py`: Akuma's anti-air wording says Gou Shoryuken.

## 2026-11-25 (tracker retired)
- The SF6 Replay Tracker sheet and its dashboard are retired: the SHOTOKAN site is the long-term view of sf6.db. shared-core-review no longer refreshes the sheet after ingest, `skills/shared-core-review/references/shared-core-tracking.md` is removed, and sf6-replay-analysis / full-review-report no longer mention the tracker. `sf6db_export.py` stays (overview_from_db.py imports it).

## 2026-11-24 (punish windows)
- New block punish check in `shared_core_analyze.py`: every time a player leaves blockstun while the attacker is still recovering by 5+ frames (measured from the capture), with distance and range (close <= 1.6, mid <= 2.6, far; `PUNISH_CLOSE` / `PUNISH_MID`), and what the defender did (punished, pressed but didn't connect, Drive Parry, jumped, dashed, held / walked). Moves restarted or cancelled during the blockstun are frame traps and skipped. Written to `punish_windows.json` and a "Block punish windows" section in report.md.
- New `tools/frame_data/<char>.json` for 32 characters: SuperCombo wiki Block Adv by input (pulled 2026-11-24), plus `aliases` from analyzer labels to inputs for specials (Ryu, Ken, Akuma, Guile, Sagat, Cammy so far; `?` takes L/M/H from the label, OD doubles the button). Each window is checked: `ok`, `later hit blocked` (multi-hit moves measure less minus than the wiki's first-hit value; still a real window), `wiki disagrees` (left out of counts) or `unverified`.
- sf6.db: new `punish_windows` table; set and game stats `punish_windows_close/mid` and `punishes_landed_close/mid`. Today's 13 ranked sets re-run and re-ingested: .shog had 10 close windows and punished 5 (2 Drive Parries after OD DPs, 2 presses that didn't connect, 1 held). Older sets have no punish data yet.
- quick-review-report reports block punishes; full-review-report adds a missed-punish check and keeping `frame_data` aliases up to date.

## 2026-11-24 (spectra pool)
- Spectra are scored against everyone except the configured player. New `tools/spectra_calibrate.py DB [--min-games 10] [--dry]`: the 20/40/60/80th percentile cut points come from every player-set except the configured player's, each other player weighted equally (min(1, games/10), so players with under 10 games count less), stored in sf6.db (settings `spectra_cuts`); every set is re-scored. `spectra.py` loads them (`load_cuts`) and keeps each score's raw value; `spectra_backfill.py` stores raw values in a new `spectra_raw` table. Run on sf6.db: pool 234 player-sets from 122 players (effective weight 47), 90 of .shog's and 447 other scores moved. .shog's mean Risk tolerance is now 3.7 (everyone else 2.9) and Temperament (offense) 2.8 (3.2).
- New `tools/player_baseline.py DB [--days 7]`: the configured player's set against the median of their own sets in the previous 7 days (spectra raw values with the change on the 1-5 scale, and per-game stats), in a new `player_baseline` table. `shared_core_db.py ingest` runs it.
- New `tools/character_baselines.py DB [--include-player]`: per-character baselines without the configured player, for sf6-character-notes (updated: Cammy now 2.1 forward jumps, 1.9 Drive Rush, 1.5 Drive Parry a round without .shog; his own 2.5, 2.5, 1.1).
- sf6-character-notes: Marisa section (Gladius armor loses to lows in every version, Scutum's counter-throw against Hooligan > Silent Step, plus-frame charged normals).

## 2026-11-24 (tiers)
- quick-review-report loads `sf6-character-notes` (character baselines before calling a rate a habit or leak); `sf6-coach-shog` and the other guideline skills load only in full-review-report. TODO: decide whether sf6-coach-shog belongs in Quick.
- Reviews run in tiers: `sf6-replay-analysis` is now a short entry point that loads `shared-core-review` (every review: setup, played order, blind prediction, analyzer, storage, ingest, grading, wording rules), then `quick-review-report` (generated reads and habits, numbers, lessons held, the Quick reply), then for Full and Tournament reviews `full-review-report` (guideline skills, frame data, video checks, chess or poker, review_docs, the Full reply, Tournament). A Full review starts from the Quick draft. Content moved, not dropped; the stale Quick step (`ranked_build.py` / `ranked_overview.py` cards) is gone.
- Reference files renamed by tier: `shared-core-capture-data.md`, `shared-core-recording-from-ids.md`, `shared-core-video-processing.md`, `shared-core-player-spectra.md`, `shared-core-tracking.md` (in `skills/shared-core-review/references/`), `full-review-guideline-checks.md`, `full-review-report-checks.md` (in `skills/full-review-report/references/`). Live copies go in `<coaching folder>\skill-refs\<tier skill>\`.
- Review-step scripts renamed (clean rename, old names removed): `analyze_capture.py` → `shared_core_analyze.py`, `blind_manifest.py` → `shared_core_blind_manifest.py`, `sf6db.py` → `shared_core_db.py`, `quick_dashboard_from_db.py` → `quick_review_reads.py`, `decision_presses.py` → `full_review_decision_presses.py`. Imports, README, GETTING-STARTED and skill copies updated; libraries and maintenance tools keep their names. Earlier changelog entries keep the old names. For `relabel_moves.py`, an old analyzer from before this change is `tools/analyze_capture.py` in git.

## 2026-11-24 (evening)
- Luke's moves are named: Flash Knuckle L / M / H / OD (`HADOSHO` / `MOROTE_M` / `MOROTE_H` / `FLASHKNUCKLE_EX`, read from the order in his move export; `HADOSHO` used to read as Rising Uppercut), Avenger > Impaler and Avenger > No Chaser, SA1 Vulcan Blast, SA2 Eraser, SA3 Pale Rider and the Critical Art (they showed as `MOROTE_M`, `Super HADOUKEN`, `Super Ereser` and so on).
- Fix: `relabel_moves.py` only compared labels that changed, so an old label that partly stayed the same ("Rising Uppercut" covered both the real Rising Uppercut and `HADOSHO`) was swapped everywhere. It now counts unchanged raw names too and leaves such labels alone (reported). Bison, Cammy and Ken relabels checked: not affected.
- New `tools/relabel_resolve.py DB TOOLS_DIR REPLAYS_DIR CHAR "label|label" SETKEY ...`: resolves the labels `relabel_moves.py` leaves ambiguous, row by row, by re-running the analyzer on the set's captures and matching hits (game, round, timer, damage, hits) and timings; replaces that character's usage rows per game.
- Run on sf6.db: 12 Luke hits relabelled, 2 ambiguous hits resolved in older sets (one Flash Knuckle, one Avenger > Impaler); the Solid set was re-analyzed and re-ingested with its reads and habits.
- Fix: Quick reviews got no player reads or habits once the quick-dashboard step was retired, because `quick_dashboard_from_db.py --write-reads` only covered sets numbered on that dashboard. New `--set SET_KEY` (repeatable) builds and writes just those sets, on a dashboard or not, using the set's own focus player. sf6-replay-analysis now runs it with `--set`.
- sf6-replay-analysis: review games in the order played, not recorded, unless told otherwise; the order comes from the Buckler battle log's `uploaded_at` (IDs and times only, read before the prediction), and `game_times` goes in META.

## 2026-11-24 (later)
- M. Bison's moves are named: Scissor Kicks (Double Knee Press; L, M/H and OD), Shadow Rise and its follow-ups (Head Press, Somersault Skull Diver, Devil Reverse), Backfist Combo, Psycho Crusher Attack, Bison Warp, Psycho Mine explosion, his 5MP target combos, SA1 Knee Press Nightmare, SA2 Psycho Punisher, SA3 Unlimited Psycho Crusher and the Critical Art. His supers now count in the Risk tolerance spectrum.
- Cammy's Hooligan Combination and its follow-ups are named (Razor's Edge Slicer, Fatal Leg Twister, Reverse Edge, Silent Step), plus Lift Combination (4MP~HK) and her 5HP~HK target combo. They used to show as FC_*, RAZEREDGE, REVEDGE and so on.
- New `tools/relabel_moves.py DB OLD_ANALYZER.py MOVES_DIR`: brings stored move labels up to date by labelling every move in each character's export with the old and the new analyzer and swapping the labels that changed (ambiguous ones are reported and left). Replaces the Ken-only `ken_relabel.py`. Run on sf6.db: 80 hits, 10 timings and 411 usage rows relabelled, damage unchanged.

## 2026-11-24
- Ken's moves are named: Jinrai Kick and its follow-ups (Kazekama Shin Kick low, Gorai Axe Kick overhead, Senka Snap Kick, Kasai Thrust Kick after OD Jinrai; the analyzer used to call the follow-ups "Jinrai Kick (L/M/H)"), Quick Dash > Thunder Kick / Forward Step Kick / Emergency Stop, Chin Buster (5MP~HP), Triple Flash Kick, SA1 Dragonlash Flame, SA2 Shippu Jinrai-kyaku, SA3 Shinryu Reppa and the Critical Art. Follow-ups were identified from the capture sequences (the "M" follow-up hit crouch-blockers, so it's the overhead). Ken's supers now count in the Risk tolerance spectrum. New `tools/ken_relabel.py DB` brings an existing database's Ken labels up to date without re-ingesting.
- Quick-dashboard retired as a review step: sf6-replay-analysis no longer ingests with `dash` or uploads dashboard data. After a Quick review, `quick_dashboard_from_db.py --write-reads` still writes its reads and habits to the database. How the dashboard was built is kept in `docs/archive/quick-dashboard.md`.
- spectra_backfill.py (run by every ingest): a Full review's `spectra_override` in review_docs archetypes now changes the computed spectra (spectra table and the archetypes rows). Before, the override was stored but never applied. player-spectra.md reference: the override is keyed by the spectrum's internal key (`elasticity`, not "Adaptability").
- `sf6-meta-description.md` moved to [shotokan-sf6/meta-docs](https://github.com/shotokan-sf6/meta-docs).
- Skills: new reviews go in `reviews\<YYYY-MM>\<date>_<type>_<opponent>\` and one-off analyses in `work\` (sf6-replay-analysis section 0, sf6-review-dashboard local copies).
- Skills: sf6-replay-analysis (about 8,800 words down to 3,100) and sf6-review-dashboard (6,800 down to 1,300) split into a core plus `references/` files: capture data, guideline checks, report checks, player spectra, recording from IDs, video processing and tracking; datasets, lens and story, page layout, `page-css.html` and `helpers.js`. Nothing removed, only moved. The live skills read the references from `<coaching folder>\skill-refs\`. skills/README explains it.
- No player hard-coded: the player in focus comes from `shotokan.json` in the coaching folder (`player_name`, `other_names`, `cfn_id`), or `SHOTOKAN_PLAYER` / `SHOTOKAN_CFN_ID`. `paths.py` exposes `PLAYER`, `PLAYER_NAMES`, `PLAYER_CFN` and `require_player()`. `sf6db.py history`, `profiles_from_db.py`, `quick_dashboard_from_db.py`, `overview_from_db.py`, `ranked_build.py` (including its set subtitle and damage finding), `spectra_backfill.py` and `decision_presses.py` default to it instead of `.shog`, and say how to set it when it's missing. `decision_presses.py` adds your names automatically (`--no-me` to leave them out) so `--player` is only needed for the comparison players. `batch/buckler_replays.py`'s CFN ID is now optional and defaults to `cfn_id`. README: Player section; `.env.example` lists the two variables.

## 2026-11-23
- Blind predictions: new `tools/blind_manifest.py` (first game's header only; withholds round results, later games' MR/LP, the number of games and frame data). `sf6db.py predict DB PREDICTION.json` stores a prediction before the analyzer runs in a new `predictions` table, refuses a set already ingested and can't be replaced after ingest; ingest links the prediction to its set and records the grade. `sf6db.py history` returns pre-set history (vs this player, the character matchup, the opponent's reads and habits, your recent leaks) only from sets before `--before`. replay-review-prediction skill copy updated.
- No machine-specific paths in code: new `tools/paths.py` reads `SHOTOKAN_HOME`, `SHOTOKAN_REPLAYS`, `SHOTOKAN_DB`, `SHOTOKAN_CAPTURE_DIRS` and `SHOTOKAN_RANKED_DIR` from the environment or `tools/.env` (see `tools/.env.example`), with defaults relative to the coaching folder. `beh_cache.py`, `ranked_build.py`, `lethal_backfill.py`, `spectra_backfill.py` and `decision_presses.py` use it (captures are found by replay ID as `.json` or `.json.gz`; `decision_presses.py`'s DB now defaults to `SHOTOKAN_DB`). `batch_record.py` takes `SHOTOKAN_HOME` / `SHOTOKAN_REPLAYS` (`REPLAYS_DIR` still works) and no longer defaults to a D: path. README: new Paths section.
- Docs: sf6-meta-description.md "What the data says" rewritten for 122 compared sets (archetypes, what separates winners and what doesn't, decision presses, button economy, prediction accuracy vs the higher-MR baseline) and the winner profile corrected (Initiative even, Resource use 3.9 vs 2.2, Drive Reversal about 2x in losers, wake-up damage not wake-up blocking, Arjun's white health). README: white-health damage, decision presses, spectra at ingest, backfill and rescore tools, Economy of buttons. GETTING-STARTED and TODO updated; skill copies (sf6-replay-analysis, sf6-coach-shog) match the live skills.
- Decision presses: a throw now counts as landed when the opponent is held, not only when its damage arrives inside the ~70-frame window. Long throws (Juri's) were all counted as whiffs before.
- Spectra on every ingest: `sf6db.py ingest` now computes the eight player spectra for the set it just ingested (spectra table, and attached to the review's hand-written archetypes), adding the set's replays to `beh_cache.json` first so Composure, Initiative, Resource use and Temperament (offense) aren't left blank. `--no-spectra` skips it. New `tools/spectra_backfill.py DB [SET_KEY ...]` fills sets that have none (until now only the batch ingest scripts computed spectra, so a plain ingest left them empty).
- Decision presses in detail: analyze_capture.py now returns each decision press with its situation (air button, vs a jump, wake-up, after blocking, own pressure, oki, after a hit, or neutral close / mid / far), the move, what the opponent was doing, and the first outcome within about 70 frames (landed, blocked, parried, whiffed, got hit, whiff punished). New `tools/decision_presses.py DB --player NAME[,ALIAS] [--char C]` compares players: presses per round by situation, outcome rates, and the top moves per situation with how often each landed or got them hit (throw presses on wake-up or after blocking are reported as throw techs).
- Damage now counts white (recoverable) health. A hit's damage is permanent life lost: the drop in `hp_recoverable_cap` over the combo, including any white health the hit cashed in; a hit that only adds white health (Arjun's Indomitable Defense counter, Drive Reversal) counts 0. New hit fields `recoverable` (white health the combo added) and `white_cashed` (white health it wiped out), also stored in sf6db.py's `hits` table. On a C.Viper set, lost rounds that didn't add up to a full life bar went from 10 of 23 to 2; the old count ran about 5% low.
- Damage is read from the frame before the first hit (some moves leave the victim in a damage state with no hitstun, so the old lookback read HP after the hit), runs on while the victim is still being hit or held (cinematic supers log their last hits late), and never reaches back into the previous combo on the same victim (no more double counting).
- Command grabs whose hits land long after the Throw stat (Arjun's Ghastly Interrogation, about 145 frames) are no longer counted twice, and are tagged as throws.
- Arjun's moves are named: Arm of Justice (+ follow-up), Breathing Ring / Breathing Shockwave, Indomitable Defense (stance, counter) and Moral Breakdown, Divine Pillar, Cruel Shoulder and Justice Beyond, Ghastly Interrogation, SA1 Howling Destruction, SA2 Instant Oblivion, SA3 Yaksha's Order. Divine Pillar (`03`) and Cruel Shoulder (`623P`) are inferred from how the moves behave. Hits from a pillar or ring set up earlier are credited to that move instead of Arjun's walk or jump.
- `tools/rescore_damage.py`: re-scores damage in an existing history database from the captures, without re-ingesting (reads, habits, review docs and press counts are kept), and recomputes the damage-based set_stats and game_stats.

## 2026-11-22
- sf6db.py: new `game_stats` table, the same metrics as `set_stats` per game with the character played, written on every ingest. `tools/game_stats_backfill.py` fills it for sets ingested earlier (from the stored hits, events and timings; press counts need a re-ingest).
- Moved to the shotokan-sf6 organization (was shogberg/SF6-SHOTOKAN): links to shotokan-sf6/mods and shotokan-sf6/web.
- batch/buckler_replays.py: pull a player's last 100 replay IDs from Buckler by CFN ID, for batch_record.py --file (BUCKLER_COOKIE in .env).
- GETTING-STARTED.md: Buckler pulls, predictions on every review, lethal burnouts, every reviewed set in the database, gzipped captures, the dashboard tabs and the new web pages.
- sf6-meta-description.md: data findings from 69 compared sets (winner vs loser): Resource use revised to 4, Initiative to 3, throws, counter hits and punish counters, wake-up blocking, Drive Reversal, burnouts and anti-airs as weaker signals, archetype win rates, and the measures still to fix.
- TODO.md: planned work (button sequencing, offensive structure, matchup-specific punishes, missed whiff punishes, long-term tracking and prediction, pro replays).
- Burnouts: a burnout that starts inside the player's own combo that kills (the opponent stays in hitstun until their HP hits 0) is logged as a `lethal burnout` and no longer counts as a burnout in counts, tiles, spectra or advice. `tools/lethal_backfill.py` relabels burnouts already in a history database.

## 2026-11-21
- Skills: added `sf6-coach-coosco` (Coosco's replay-breakdown lessons) and `sf6-character-notes` (per-character baselines and notes).
- Skills: added `sf6-coach-shog` (coach .shog's rules and theories). `sf6-coach-doctaafrikan` is now kept local and gitignored.
- Elasticity (Adaptability spectrum): only a losing plan counts as inelastic. Reusing a punished move counts when the player lost that game or was behind in the set, weighted 1.5x if the move kept getting punished. In a won game, a reused move only counts at 3,500+ damage. Keeping a winning plan scores 3/5, "Kept a winning plan".
- Lenses: "Pressed after turn ended" is split out of "Unsafe move punished" (a new press after the attacker's blockstring ended, rather than a blocked move that was unsafe).
- Lenses renamed: "Counter-hit at mid range", "Whiff punished", "Challenging pressure" and "Challenging okizeme". Damage taken per lens is now stored as raw damage as well as a share.
- Button economy: the analyzer writes `presses.json` with total presses and decision presses (presses while the opponent isn't busy getting hit or knocked down).
- Throw techs: defensive throw presses are labelled "Throw tech attempt", kept apart from offensive throws.
- Reversals: reversal hits (an invincible special or super out of blockstun) are tagged as their own hit kind.

## 2026-11-20
- The wip dashboard is renamed quick-dashboard.
- Raw Drive Rush counts at half weight in the risk spectrum, and is a leak only when it gets checked and the player doesn't adjust.
- Quick reviews: generated text is character-aware.

## 2026-11-19
- sf6db ingest: reads and habits default to the review's archetypes and habits.
- batch: documented the working replay navigation.
- Skills added: Coach Juzzy (tips and sessions), Maj's Footsies Handbook and the FGC glossary.
- GETTING-STARTED guide for first-time Claude users, including Quick vs Full vs Tournament reviews.
- Skills use placeholders for personal details.
- First release: review tooling (analyzer, history database, dashboard builders) and the SHOTOKAN Claude skills.
