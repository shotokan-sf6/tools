# Collecting Street Fighter 6 replay data: what we've learned

A guide for anyone who wants to collect frame data from SF6 replays, written from building SHOTOKAN (about 4,250 captured games,
1,650 sets, as of December 2026). It covers the whole pipeline (finding replays, recording them, what the capture holds, turning
it into analysis) and the mistakes we made on the way, so you don't have to repeat them. Section 8 lists the problems we haven't solved yet.

Related documents:
- [batch/README.md](../batch/README.md): recording replays by ID (setup, menu navigation, troubleshooting).
- [GETTING-STARTED.md](../GETTING-STARTED.md): a first review with Claude.
- Mods repo [docs/capture-reference.md](https://github.com/shotokan-sf6/mods/blob/main/docs/capture-reference.md): every field
  in a capture file, the game object it comes from and its units.
- [skills/shared-core-review/references/shared-core-capture-data.md](../skills/shared-core-review/references/shared-core-capture-data.md):
  the analyzer's decoding rules in detail.

## 1. The pipeline
| Step | Tool | Output |
|---|---|---|
| Find replay IDs | `batch/buckler_replays.py` (a player's battle log on Buckler) | `ids_<CFN ID>.txt` (+ optional JSON with players, characters, MR, round results) |
| Play and record them | `batch/batch_record.py` + `batch_replays.lua` (in game) + OBS; `--no-obs` = fast, no video | `<ID>.mp4` |
| Capture every frame | `capture_replay.lua` (in game, runs during any replay) | `<ID>.json` (gzip it: `<ID>.json.gz`) |
| Analyze | `tools/shared_core_analyze.py OUTDIR FOCUS_PLAYER FT2 capture...` | hits, combos, presses, punish and whiff windows, jump-ins, report.md |
| Store | `tools/shared_core_db.py ingest DB OUTDIR META.json` | SQLite database |

The in-game scripts are in the [mods repo](https://github.com/shotokan-sf6/mods); everything else is here.

## 2. Finding replays (Buckler)
- **Buckler only lists a player's last 100 matches**, per tab: the all-battles log, and separately the Ranked, Custom Room and
  Battle Hub tabs (`--type ranked` etc.), each with its own last 100. Pull often if you want everything a player plays.
- **Replays stay playable by ID until a game patch**, even after they drop off Buckler's list. Keep your ID files; after a balance
  patch old IDs stop working, so record before patches.
- Battle types: 1 ranked, 2 casual, 3 Battle Hub, 4 custom room (the capture's `battle_type` uses the same numbers).
- It needs your own logged-in Buckler session cookie (see batch/README.md). Keep it private; it expires, and a 403 means paste a
  fresh one.
- **Don't hammer it.** One page per 1.5 s, one player at a time; a 405 with a firewall header is a rate limit (wait a few
  minutes), 503 is maintenance, and an HTML 404 means the site was redeployed (the script refetches the Next.js build id once).
- Rankings: `batch/buckler_ranking.py` reads the Master rankings (`/ranking/master.json` on the same Next.js data route,
  20 players a page, overall or per character with `character_filter=4&character_id=<slug>`). Character slugs are mostly
  lowercase names (`cammy`, `chunli`, `deejay`, `honda`, `cviper`), but some are the Japanese names: `gouki` (Akuma), `vega`
  (M. Bison). New characters need adding to its list.
- The battle log JSON has round results and each player's MR **after** the match. If you make blind predictions before analysing,
  don't print it first: it gives results away (we did this once).

## 3. Recording
- With OBS one replay takes about 2.5-3 minutes with intros and menus, so 100 replays is 4-5 hours. Without video (`--no-obs`) it
  takes about a minute, so 100 replays is under 2 hours. Recorded IDs are skipped on a rerun.
- **Why no-video recording can be fast (2026-12-23).** Speeding up the game's clock would lose data: a script that reads once per drawn frame misses
  the battle frames in between. So the capture script reads inside the game's own battle loop, once per battle frame, and lets
  the game run up to 15 of them before it draws. In our tests every field was the same as in normal-speed captures during the fight. The end of each round and the
  time after a K.O. stay at normal speed: fast-forward there made the game wait longer before the next round.
- **Check a capture before you trust it.** A replay is the game playing the inputs again, and now and then it ends up in another
  fight than the match ("drift"). It was seen after 25 or more replays in one game session, and a restart cured it. The capture looks normal,
  so compare it with the replay's own data: `RoundInfo[n].SAGaugeStart` holds both super gauges at the *end* of round n, despite its name.
  Read it when the match starts: the game writes into `RoundInfo` while it plays. `batch/capture_check.py` does this for every
  capture, plus who has health left and, in fast captures, the round's length, missing frames and failed readings.
- Write into each capture which script version and mode made it. We didn't until version 4.0, which made older problems hard to trace.
- The batch script presses keys in the game: keep the mouse pointer off the game window (menus follow the pointer) and don't play
  while it runs. Only one run at a time.
- OBS is optional. Videos are about 140 MB each; captures about 20 MB raw and 0.4 MB gzipped (about
  50x smaller), so gzip captures as soon as they're filed.
- A replay left before the end never saves (the capture only writes at match end) and its frames are thrown away.

## 4. What a capture holds
Full field list in the mods repo's capture reference. The parts that matter most:
- Per frame, per player: action id (the move or animation) and frame within it, life (plus the white recoverable part), Drive,
  super, burnout, position and speed, hitstun / blockstun / hitstop, invulnerability, juggle state, combo count, **raw input bits**.
- Per hit: attacker and victim moves, the game's counter-hit and punish-counter flags (capture v3.6+), the hit's damage, hitstun
  and Drive drain.
- Battle stats (perfect parries, throw techs, Drive Reversals, Drive spent by kind), recorded when they change.
- The replay header: replay ID, CFN names and IDs, MR and LP before the match, battle type, control type, round results.
- Move names come from a separate export (`export_moves.lua`, shipped for the whole roster): action id -> animation name.

## 5. Decoding: rules and traps
Each of these cost us a wrong number at some point.

**Units and time**
- Positions are fixed point: divide by 6,553,600. **2 units = 1 training-room square**; walls are at about ±7.65.
- Gauges: Drive and super are 10,000 a bar (Drive 60,000 = 6 bars). Life is 10,000 for most characters.
- `round` is 0-based in frames; `round_timer` is the clock the players see (99 down), which is what to quote ("R2 @77").
- Two captures of the same replay can differ by a few frames right after each K.O. (drawn-frame reading). Compare them by round and
  `stage_timer`, never by frame index.
- Frames with no change are dropped (pauses, hitstop), so count time with `stage_timer` / `round_timer`, not frame indexes.
- Live play is `fight_st == 4`; round intros and KO / outro frames are other values. Filter to live play for corner time,
  burnouts and punish windows.

**Inputs**
- Bits: `0x1` up, `0x2` down, `0x4` screen-left, `0x8` screen-right, `0x10` LP, `0x20` MP, `0x40` HP, `0x80` LK, `0x100` MK,
  `0x200` HK. Directions are screen directions: forward is `0x8` when the player faces right (`dir` 1).
- A press is a bit that is on now and off on the previous frame.
- Verified on Classic controls only. Modern-control inputs (and the `CommandType` 1 they report) need their own check.

**Move names**
- Names are the game's internal animation names (`ATK_5MP`, `SPA_CANNONSPIKE_H`, `NGA_...` throws), and many characters' specials
  have only numbered names (`SPA_03`, `SPA_236K`). Map them to readable names per character (the analyzer's `CHAR_SPECIALS`).
- **Special strength isn't in the name.** The game reuses one animation for several strengths: every Cammy Cannon Spike, OD
  included, plays `SPA_CANNONSPIKE_H`. Checked against inputs, Cammy's Spiral Arrow name matched the pressed button about half
  the time, and 76 specials have no strength in the name at all. Read the strength from the last button pressed in the ~10 frames
  before the special starts.
- **OD** is best read from the 2-bar Drive drop (15,000+ within 12 frames of the start), not the name.
- An OD or multi-part special's later phases (rise, landing, loops) are separate actions with their own ids; carry the start's
  label through them, or hits during a loop get the loop's name (we mislabelled ~200 Blanka Vertical Rolling hits this way).
- `DRD_*` is a guard animation, not Drive Rush. Drive Rush is `ATK_CTA_RUSH` / `ATK_CTA_DASH`; `ATK_CTA_4` is Drive Reversal.
- Captures from script versions before v3.1 can carry the previous match's character ids; check moves against the move lists.

**Hits and damage**
- Damage is the drop in the **recoverable cap** (`hp_recoverable_cap`), not in `hp`: white life a hit cashes in counts, chip that
  only adds white life (Arjun's pressure, Drive Reversal) doesn't.
- Counter hit and punish counter: use the capture's flags (v3.6+). Older captures need an estimate (first-hit damage at least
  ~1.15x the move's base damage for a counter hit; hitstun 2 frames longer than counter-hit hitstun for a punish counter).
- Read the victim's state about 15 frames before the hit: at the hit frame it's always DAMAGE.
- Round winners: use the header's `round_results` (`win_player` 0 = P1); `finish_type` 0 means the round wasn't played.

**Drive Rush**
- Classify by cost, not position: a 3-bar drop is a Drive Rush cancel (combo cancel when the opponent is being hit, pressure cancel
  when blocking); Drive Parry > Drive Rush costs 1 bar and is a raw Drive Rush even inside a blockstring. Before we fixed this,
  about 30% of logged "cancels" were parry rushes.

**Anti-airs and reactions**
- An anti-air is a grounded attacker hitting an airborne victim (posY > 0.3 or a jump state) on the first hit. When counting
  anti-airs by move, **drop juggles**: specials that start while the opponent is in hitstun, blockstun or a juggle. Without that
  filter combo enders swamp the count (we first read Cannon Spike anti-airs as mostly heavy; they're mostly light).
- Whiff punishes: only count recovery windows of 15+ frames. Shorter ones can't be punished on reaction (a punish there is a
  spacing trap or a pre-pressed button).

**Burnout**
- Burnout is the incapacitated flag. Count a burnout that starts inside the player's own killing combo as a lethal burnout (spending
  everything for the kill is correct); a super's cinematic counts as still in the combo.

## 6. Storage and reprocessing
- Keep the raw captures (gzipped) and the videos: analyzer fixes keep coming, and every fix means re-analyzing old captures. We've
  re-run the whole collection several times (damage rescoring, Drive Rush classes, Blanka rolls, special strengths).
- Make reprocessing cheap: analysis runs at about a second a set; per-set extras (lethal checks, archetypes) are better run once
  for the whole database afterwards than once per set.
- Back the database up before every bulk write.
- Frame data (block advantage) comes from the SuperCombo wiki, which blocks scripted fetches with a bot check; cache it per
  character (`tools/frame_data/<char>.json`) and re-pull after balance patches.

## 7. Being a good citizen
- The data is about real players. Ask before publishing someone's stats, and keep cookies, account details and raw captures out
  of public repos.
- Pull from Buckler slowly and only what you need.
- Credit the work this builds on: rkaganda's SF6_replay_capture and sf6_replays_data, alphazolam's MMDK, sfbuff (alanoliveira),
  the SuperCombo wiki.

## Meaty timing and frame advantage (2026-12-10)
A move's advantage depends on which active frame makes contact. With k the active frame that hit (1 = first), advantage = listed advantage + (k - 1): the later active frames are skipped, so the attacker recovers sooner. A hit at the edge of a move's reach contacts on a later active frame for the same reason. Drive Rush normals add their own bonus on top.

From a capture: on the first frame where the defender's `blockstun` (or hitstun) goes above 0 while the attacker is in the move, k = the attacker's `action_frame` - startup + 2 (startup from the wiki; `action_frame` counts from 0). The advantage can also be measured directly: the frame the defender's blockstun reaches 0 minus the frame the attacker leaves the move. Checked on Cammy 2HP (startup 10, 4 active, +1 on block): k 1 to 4 measured +1, +2, +3, +4, and +5 from Drive Rush. Measurements are only unreliable when blockstun is interrupted (another hit, a parry, a trade).

## 8. Open challenges (not solved yet)
Problems we know about and haven't got through. If you solve one, we'd like to hear how.

**Character resources (stocks, gauges, modes)**
Many characters have a resource that changes what combos and set-ups are possible, and the capture doesn't hold most of them.
- **Tracked:** Mai's flame stocks (Homura). No readable counter was found in game memory, so they're derived from action ids:
  SA1 hitting or whiffing (not blocked or punished) sets 5 stocks, each powered special spends one, and they reset every round.
- **In the capture but not used yet:** installs and modes show in the player's `style_timer` (the capture's `buff`):
  Guile's Solid Puncher and Blanka's and Yasmine's level 2 at 1,500 frames, Juri's Feng Shui Engine at 600. Yasmine's Bayani mode
  is probably there too (not confirmed).
- **Probably found:** Jamie's drink level is likely `style_hosei_atk` (steps 90 / 95 / 100 during a match); not matched to the
  drinks yet. Kimberly's value jumps to 111 once (likely her level 2).
- **Not found on the player objects** (two memory probes so far): A.K.I.'s poison and M. Bison's Psycho Mine (both sit on the
  opponent), Juri's Fuha stocks, Lily's wind stocks, Ingrid's sun stocks, Ryu's Denjin charge, Kimberly's spray-can stocks (and the
  can's explosion is its own hit). Next options: a probe of the per-player command storage, where charge state lives, or rules
  from action ids like Mai's (gain, spend, maximum and round reset per character).
- Until a resource is tracked, combo routes that need it look as if anyone could do them, so a combo library or lethal check can
  suggest a route the player couldn't do at that moment.

**Inputs and controls**
- Modern controls: the input bits haven't been checked, and Modern's assisted specials (one button) won't decode as a motion plus a
  button. Needs a Modern player's replays checked against the moves they did.
- Strength from inputs works by matching the last new button; a special done with a buffered or piano input can pick up the wrong
  button. We haven't measured how often.
- Charge characters: `charge` records the charge state, but nothing reads it yet (e.g. whether a charge special was available when
  the player walked forward).

**Move names**
- Several characters' specials only have numbered internal names (`SPA_03`, `SPA_236K`) and some supers have odd ones. Each one
  needs mapping by hand, by checking the move in training mode or on video, and a new character or a patch can add more.
- Some moves run as two action ids back to back (Cammy 5HK, Mai 2MP), and some specials' phases change id mid-move; every rule that
  looks at "the move" has to know which ids belong together.
- C. Viper: her super jumps aren't counted as jumps, and her Drive Rush isn't labelled, so her jump and Drive Rush numbers are wrong.

**Game state not in the capture**
- `finish_type` (how a round ended) is only partly mapped: 6 super art, 7 Critical Art, 3 likely time over.
- `margin_frame`, the `stance` values and most of `damage_info` haven't been worked out.
- Projectiles: captures from script versions before 4.0 hold only the first 16 objects of each round. The game gives every object
  a new slot until the round is over, and we read 16 slots, so long rounds with many fireballs lack the later ones.
- Hitboxes and hurtboxes aren't captured. `box_probe.lua` measures them per character in training mode, but only Cammy, Mai and
  Luke are done; the rest use reach estimated from hits that connected.

**Data sources**
- Frame data (block advantage, startup, invulnerability) comes from the SuperCombo wiki by hand, because its bot check blocks
  scripts; it has to be re-pulled after every balance patch.
- Buckler only lists the last 100 matches per tab and needs a personal login cookie, so collecting a player's history means
  pulling regularly.
- A patch makes older replay ids unplayable, so anything not recorded before a patch is lost.

**Judgement the data can't make**
- Intent: whether a whiffed button was a feint, a dropped combo or a misinput; whether a short dive kick was a bait. The capture
  shows what happened, not why, so reviews still check key moments on video.
- One-frame timing (a meaty versus a frame later, a 1-frame link) needs the game's frame meter, which the capture doesn't record
  as the player saw it.
