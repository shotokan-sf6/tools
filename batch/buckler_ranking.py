r"""buckler_ranking.py: pull the Master rankings from Buckler (streetfighter.com/6/buckler/ranking/master).

Two lists, with the same Next.js data route buckler_replays.py uses for the Battle Log:
  1. Top N players overall by MR, one row per player (their highest-rated character): character_filter=2.
  2. Top K players of each character: character_filter=4&character_id=<id>.
Both use platform=1, home_filter=1 (all regions), season_type=1 (the current phase), as on the site's own ranking page.
  3-4. The same two lists for North America (2026-12-09): home_filter=2 (a region) with home_category_id=5 (North America;
     Buckler's regions: 1 Africa, 2 Asia, 3 Europe, 4 South America, 5 North America, 6 Oceania). --na-top / --na-per-char.

Usage (from tools\batch):
  py buckler_ranking.py                      # top 500 overall + top 20 per character
  py buckler_ranking.py --top 500 --per-char 20 --out ranking_2026-12-09
  py buckler_ranking.py --top 0 --per-char 20 --chars luke,jamie   # only some characters
  py buckler_ranking.py --top 20 --per-char 0 --raw ranking_raw.json # a quick look, saving Buckler's raw pageProps

Writes <out>.json (both lists, with every field Buckler returned for each row) and <out>.tsv (list, rank, CFN ID, name, character, MR),
and marks players already in sf6.db and flagged notable. Needs the logged-in Buckler cookie, read the same way as buckler_replays.py
(BUCKLER_COOKIE in tools\batch\.env, or --cookie-file). Waits --delay seconds between pages (default 1.5); on a 405 rate limit, stop and wait.
"""
import argparse, datetime, json, os, random, sqlite3, sys, time, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from buckler_replays import BASE, BucklerError, build_id, get, load_cookie   # same cookie, headers and error mapping

# Buckler character ids (the site's character_id URL values, the same as each row's character_tool_name; ken, gouki, cviper,
# jp checked 2026-12-09; arjun and yasmine added 2026-12-09). --chars overrides. Rows of another character are dropped and reported, so a wrong id shows up.
DEFAULT_CHARS = ["ryu", "luke", "jamie", "chunli", "guile", "kimberly", "juri", "ken", "blanka", "dhalsim", "honda", "deejay",
                 "manon", "marisa", "jp", "zangief", "lily", "cammy", "rashid", "aki", "ed", "gouki", "vega", "terry", "mai",
                 "elena", "sagat", "cviper", "alex", "ingrid", "arjun", "yasmine"]
DB = Path(__file__).resolve().parents[2] / "history" / "sf6.db"


def params(page, filt, char=None, region=0):
    q = dict(character_filter=filt, character_id=char or "luke", platform=1, home_filter=2 if region else 1, home_category_id=region, home_id=0, page=page, season_type=1)
    return urllib.parse.urlencode(q)


def find_rows(props):
    """The ranking list inside pageProps: the first list of dicts whose rows carry a short_id somewhere (the shape isn't documented)."""
    def has_sid(x, d=0):
        if isinstance(x, dict):
            return "short_id" in x or (d < 4 and any(has_sid(v, d + 1) for v in x.values()))
        return False
    stack = [props]
    while stack:
        x = stack.pop(0)
        if isinstance(x, list) and x and all(isinstance(r, dict) for r in x) and has_sid(x[0]):
            return x
        if isinstance(x, dict):
            stack.extend(x.values())
        elif isinstance(x, list):
            stack.extend(v for v in x if isinstance(v, (dict, list)))
    return []


def total_pages(props):
    stack = [props]
    while stack:
        x = stack.pop(0)
        if isinstance(x, dict):
            for k in ("total_page", "totalPage", "max_page"):
                if isinstance(x.get(k), int):
                    return x[k]
            stack.extend(v for v in x.values() if isinstance(v, (dict, list)))
        elif isinstance(x, list):
            stack.extend(v for v in x if isinstance(v, (dict, list)))
    return None


def pick(row, *keys):
    """First value for any of keys, searched through the row's nested dicts."""
    stack = [row]
    while stack:
        x = stack.pop(0)
        for k in keys:
            if k in x and not isinstance(x[k], (dict, list)):
                return x[k]
        stack.extend(v for v in x.values() if isinstance(v, dict))
    return None


def slim(row):
    return dict(rank=pick(row, "master_rating_ranking", "ranking", "rank", "order"),
                cfn_id=str(pick(row, "short_id") or ""), name=pick(row, "fighter_id"),
                character=pick(row, "character_name", "playing_character_name", "favorite_character_name"),
                character_id=pick(row, "character_tool_name", "character_alpha", "character_id"),
                mr=pick(row, "master_rating", "rating", "mr"), league=pick(row, "league_rank", "league_point"),
                platform=pick(row, "platform_name", "platform_id"))


class Puller:
    def __init__(self, cookie, delay, raw, build=True):
        self.cookie, self.delay, self.raw = cookie, delay, raw
        self.bid, self.first = (build_id(cookie) if build else None), True   # build=False: API-only callers (T-190 phase MR)
        self.requests, self.retries, self.rate_limited, self.t0 = 0, 0, 0, time.time()

    # Pacing (shog, 2026-12-09: spread the ~94 calls out, watch for rate limiting): each request waits delay + up to 1 s of jitter.
    # A transient error (502/504, timeout) waits 20 s then 60 s and retries; a firewall rate limit (405) waits 3 minutes once and
    # doubles the delay for the rest of the run. Every slowdown is printed (the scheduled job's log keeps those lines).
    BACKOFF = (20, 60)

    def get(self, url):
        return self.call(lambda: get(url(), self.cookie))

    def call(self, fn):
        """fn() (one Buckler request) with the retry and rate-limit policy above; get() and the phase MR pull (T-190) use it."""
        tries = 0
        while True:
            self.requests += 1
            try:
                return fn()
            except (BucklerError, OSError) as e:   # OSError: timeouts and connection errors (urllib's URLError is one)
                msg = str(e) if isinstance(e, BucklerError) else f"Connection {type(e).__name__}: {e}"
                if msg == "stale-build":
                    raise
                if msg.startswith("405") and not self.rate_limited:
                    self.rate_limited += 1
                    self.delay *= 2
                    print(f"  rate limited after {self.requests} requests: waiting 180 s, delay now {self.delay:.1f} s")
                    time.sleep(180)
                    continue
                transient = any(c in msg for c in ("502", "504", "timed out", "Connection", "URLError"))
                if not transient or tries >= len(self.BACKOFF):
                    raise e if isinstance(e, BucklerError) else BucklerError(msg)
                self.retries += 1
                print(f"  retry: {msg[:60]} (waiting {self.BACKOFF[tries]} s)")
                time.sleep(self.BACKOFF[tries]); tries += 1

    def summary(self):
        return f"requests {self.requests}, retries {self.retries}, rate limited {self.rate_limited}, {time.time() - self.t0:.0f} s"

    def page(self, page, filt, char=None, region=0):
        url = lambda: f"{BASE}/6/buckler/_next/data/{self.bid}/en/ranking/master.json?{params(page, filt, char, region)}"
        try:
            props = self.get(url)["pageProps"]
        except BucklerError as e:
            if str(e) != "stale-build":
                raise
            self.bid = build_id(self.cookie)          # redeployed mid-run: fetch the new buildId once
            props = self.get(url)["pageProps"]
        if self.raw is not None:
            self.raw.append(dict(filter=filt, character=char, region=region, page=page, pageProps=props))
        if self.first:
            rows = find_rows(props)
            print(f"  pageProps keys: {sorted(props)[:12]}; ranking rows a page: {len(rows)}; row keys: {sorted(rows[0])[:12] if rows else '-'}")
            self.first = False
        time.sleep(self.delay + random.uniform(0, 1))
        return props

    def ranking(self, want, filt, char=None, region=0):
        out, page = [], 1
        while len(out) < want:
            props = self.page(page, filt, char, region)
            rows = find_rows(props)
            if not rows:
                break
            out += rows
            tp = total_pages(props)
            if tp is not None and page >= tp:
                break
            page += 1
        return out[:want]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--top", type=int, default=500, help="top N overall by MR, one character per player (0 to skip)")
    ap.add_argument("--per-char", type=int, default=20, help="top K per character (0 to skip)")
    ap.add_argument("--na-top", type=int, default=100, help="top N in North America, one character per player (0 to skip)")
    ap.add_argument("--na-per-char", type=int, default=20, help="top K North American players per character (0 to skip)")
    ap.add_argument("--chars", help="comma-separated Buckler character ids (default: the site's list, else a built-in one)")
    ap.add_argument("--out", default=f"ranking_{datetime.date.today()}", help="output name, without extension (next to this script)")
    ap.add_argument("--raw", help="also save Buckler's raw pageProps for every page fetched")
    ap.add_argument("--delay", type=float, default=2.5, help="seconds between pages (plus up to 1 s of jitter)")
    ap.add_argument("--cookie-file", help="file holding the Cookie header (else BUCKLER_COOKIE from .env)")
    ap.add_argument("--slim", help="also write the site's rankings file here (no raw fields, UTC time); only when the pull is complete")
    ap.add_argument("--slim-only", action="store_true", help="with --slim: skip <out>.json / .tsv (the hourly job)")
    ap.add_argument("--from", dest="from_json", help="don't pull: read an earlier <out>.json and write --slim from it")
    a = ap.parse_args()

    if a.from_json:
        res = json.loads(Path(a.from_json).read_text(encoding="utf-8"))
        n = write_slim(res, a.slim) if a.slim else 0
        print(f"wrote {a.slim}: {n} rows" if a.slim else "nothing to do: --from needs --slim")
        return
    raw = [] if a.raw else None
    P = Puller(load_cookie(a.cookie_file), a.delay, raw)
    res = dict(pulled_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), season_type=1, overall=[], per_character={},
               na_overall=[], na_per_character={})
    complete = False
    try:
        if a.top:
            print(f"overall top {a.top} (one character per player) ...")
            res["overall"] = [dict(slim(r), raw=r) for r in P.ranking(a.top, 2)]
            print(f"  got {len(res['overall'])}")
        chars = (a.chars.split(",") if a.chars else DEFAULT_CHARS) if a.per_char else []
        for ch in chars:
            rows = P.ranking(a.per_char, 4, ch)
            # an unknown id may come back as another character's list: keep only rows of the asked character
            ok = [r for r in rows if r.get("character_tool_name") in (ch, None)]
            res["per_character"][ch] = [dict(slim(r), raw=r) for r in ok]
            note = "" if ok else "  (none: check the character id)"
            if rows and len(ok) < len(rows):
                note += f"  ({len(rows) - len(ok)} rows of other characters dropped: {sorted({r.get('character_tool_name') for r in rows} - {ch})})"
            print(f"  {ch}: {len(ok)}{note}")
        if a.na_top:
            print(f"North America top {a.na_top} (one character per player) ...")
            res["na_overall"] = [dict(slim(r), na_rank=i, raw=r) for i, r in enumerate(P.ranking(a.na_top, 2, None, NA), 1)]
            print(f"  got {len(res['na_overall'])}")
        na_chars = (a.chars.split(",") if a.chars else DEFAULT_CHARS) if a.na_per_char else []
        for ch in na_chars:
            ok = [r for r in P.ranking(a.na_per_char, 4, ch, NA) if r.get("character_tool_name") in (ch, None)]
            res["na_per_character"][ch] = [dict(slim(r), na_rank=i, raw=r) for i, r in enumerate(ok, 1)]   # rank stays the worldwide rank
            print(f"  NA {ch}: {len(ok)}")
        # a character with fewer North American Masters than asked still counts as complete; an empty list doesn't
        complete = (len(res["overall"]) >= a.top and all(res["per_character"].get(ch) for ch in chars)
                    and len(res["na_overall"]) >= a.na_top and all(ch in res["na_per_character"] for ch in na_chars))
    except BucklerError as e:
        print(f"stopped: {e}")   # keep what was pulled so far
    finally:
        print(f"pacing: {P.summary()}")
        here = Path(__file__).resolve().parent
        if raw is not None:
            Path(a.raw).write_text(json.dumps(raw, ensure_ascii=False), encoding="utf-8")
        if a.slim:
            if complete:
                print(f"wrote {a.slim}: {write_slim(res, a.slim)} rows")
            else:
                print(f"pull incomplete: {a.slim} left as it was")
        if not a.slim_only:
            write_full(res, here, a.out)
    if a.slim and not complete:
        sys.exit(1)


NA = 5   # Buckler home_category_id for North America


def write_slim(res, path):
    """The site's rankings.json: rank, CFN ID, name, character and MR per row, written to a temp file and moved into place."""
    keep = ("rank", "na_rank", "cfn_id", "name", "character", "character_id", "mr")
    cut = lambda L: [{k: r.get(k) for k in keep if k in r} for r in L]
    out = dict(pulled_at=res.get("pulled_at"), season_type=res.get("season_type", 1), source="Buckler Master ranking, all platforms; overall and per_character: all regions; na_*: North America",
               overall=cut(res.get("overall") or []), per_character={ch: cut(L) for ch, L in (res.get("per_character") or {}).items()},
               na_overall=cut(res.get("na_overall") or []), na_per_character={ch: cut(L) for ch, L in (res.get("na_per_character") or {}).items()})
    p = Path(path)
    tmp = p.with_name(p.name + ".part")
    tmp.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(tmp, p)
    return len(out["overall"]) + sum(map(len, out["per_character"].values())) + len(out["na_overall"]) + sum(map(len, out["na_per_character"].values()))


def write_full(res, here, out):
    flags = {}
    if DB.exists():
        c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
        pid = {str(cf): p for p, cf in c.execute("select player_id, cfn_id from players where cfn_id is not null")}
        fl = {}
        for p, f in c.execute("select player_id, flag from player_flags"):
            fl.setdefault(p, []).append(f)
        flags = {cf: ("in sf6.db" + (", " + ", ".join(fl[p]) if p in fl else "")) for cf, p in pid.items()}
    rows = ([("overall", r) for r in res["overall"]] + [(ch, r) for ch, L in res["per_character"].items() for r in L]
            + [("NA overall", r) for r in res.get("na_overall", [])] + [("NA " + ch, r) for ch, L in res.get("na_per_character", {}).items() for r in L])
    for _, r in rows:
        r["shotokan"] = flags.get(r["cfn_id"], "")
    (here / f"{out}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(here / f"{out}.tsv", "w", encoding="utf-8") as f:
        f.write("list\trank\tcfn_id\tname\tcharacter\tmr\tshotokan\n")
        for lst, r in rows:
            f.write(f"{lst}\t{r['rank']}\t{r['cfn_id']}\t{r['name']}\t{r['character']}\t{r['mr']}\t{r['shotokan']}\n")
    known = sum(1 for _, r in rows if r["shotokan"])
    print(f"wrote {here / (out + '.json')} and .tsv: {len(res['overall'])} overall, "
          f"{sum(len(v) for v in res['per_character'].values())} per-character rows, NA {len(res.get('na_overall', []))} overall and "
          f"{sum(len(v) for v in res.get('na_per_character', {}).values())} per-character; {known} rows are players already in sf6.db")


if __name__ == "__main__":
    main()
