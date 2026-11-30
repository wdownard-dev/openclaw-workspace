#!/usr/bin/env python3
"""Vyro submit sweeper helper: finds live, unsubmitted TikTok posts that belong to an OPEN joined Vyro campaign.

Usage:
  vyro_sweep.py find              print JSON {"candidates":[...], "notes":[...]} or the single line NONE
  vyro_sweep.py mark KEY STATUS [NOTE...]   record the outcome in vyro-submissions.json
                                  (STATUS: submitted | blocked | pending); never marks 'submitted' twice

Inputs (all under projects/clips):
  vyro-sweep-config.json   {"tiktok_handle": "rvclips6", "max_age_hours": 6, "campaigns": {slug: {"name", "open": bool,
                            "key_prefixes": ["mw4-"], "pending_cap": 3}}}. A campaign is swept only when "open" is true
                            (set by Morpheus after a Vyro read; Vyro closes campaigns when the budget is paid out).
  buffer-state.json        key -> {status, link, sent_at} written by sync_buffer.py
  vyro-submissions.json    key -> {campaign, link, status, note}; status pending|submitted|blocked|deleted

Rules enforced here (USER.md, William 2026-11-09): TikTok only; submit within 5 min of going live (Vyro counts only
post-submission views; late submission loses views but still allowed up to max_age_hours); first pending_cap posts per
campaign, stop when pending_cap are pending with 0 approved. Buffer lag: when Buffer has no live link yet, fall back to
yt-dlp on the TikTok profile to find new videos (reported as unmapped live URLs, assigned to the only open campaign).
"""
import json, os, re, subprocess, sys, time
from datetime import datetime, timezone

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
YTDLP = next((p for p in ("/home/williamdownard/tools/ytdlp-venv/bin/yt-dlp", "yt-dlp") if p == "yt-dlp" or os.path.exists(p)), "yt-dlp")
CFG, STATE, SUBS = f"{ROOT}/vyro-sweep-config.json", f"{ROOT}/buffer-state.json", f"{ROOT}/vyro-submissions.json"


def vid(link):
    m = re.search(r"/video/(\d+)", link or "")
    return m.group(1) if m else None


def load(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def closed(c):
    try:
        return bool(c.get("closes_at")) and datetime.fromisoformat(c["closes_at"]).timestamp() < time.time()
    except ValueError:
        return False


def caption_has(link, needle):
    try:
        out = subprocess.run([YTDLP, "--print", "%(description)s", link], capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return False
    return needle.lower() in out.lower()


def ytdlp_recent(handle, hours):
    try:
        out = subprocess.run([YTDLP, "--flat-playlist", "--playlist-end", "6", "--print", "%(id)s\t%(timestamp)s",
                              f"https://www.tiktok.com/@{handle}"], capture_output=True, text=True, timeout=90).stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    res, now = [], time.time()
    for line in out.splitlines():
        parts = line.split("\t")
        if len(parts) == 2 and parts[0].isdigit():
            ts = float(parts[1]) if parts[1] not in ("", "NA", "None") else None
            if ts is None or now - ts <= hours * 3600:
                res.append({"id": parts[0], "link": f"https://www.tiktok.com/@{handle}/video/{parts[0]}", "ts": ts})
    return res


def find():
    cfg = load(CFG, {})
    camps = {s: c for s, c in cfg.get("campaigns", {}).items() if c.get("open") and not closed(c)}
    if not camps:
        print("NONE")
        return
    subs, state = load(SUBS, {}), load(STATE, {})
    subs.pop("_note", None)
    done_ids = {vid(v.get("link")) for v in subs.values()}
    pending = {}
    for v in subs.values():
        if v.get("status") == "pending":
            pending[v.get("campaign")] = pending.get(v.get("campaign"), 0) + 1
    maxage, now, cands, notes = cfg.get("max_age_hours", 6) * 3600, time.time(), [], []
    for key, st in state.items():
        if not key.endswith("-tiktok") or st.get("status") != "sent" or not st.get("link") or key in subs:
            continue
        if vid(st["link"]) in done_ids:
            continue
        try:
            age = now - datetime.fromisoformat(st["sent_at"].replace("Z", "+00:00")).timestamp()
        except (KeyError, ValueError):
            age = None
        if age is not None and age > maxage:
            continue
        slug = next((s for s, c in camps.items() if any(key.startswith(p) for p in c.get("key_prefixes", []))), None)
        if slug:
            cands.append({"key": key, "campaign": camps[slug]["name"], "link": st["link"], "age_min": None if age is None else round(age / 60)})
    known = {vid(c["link"]) for c in cands} | done_ids | {vid(s.get("link")) for s in state.values()}
    # Buffer-lag fallback: the handle also carries non-campaign videos (gaming guides), so only look when a Buffer post for
    # an open campaign is scheduled or sent without a link yet, and require the campaign's required caption text.
    waiting = {slug for slug, c in camps.items() for k, st in state.items() if k.endswith("-tiktok")
               and any(k.startswith(p) for p in c.get("key_prefixes", []))
               and (st.get("status") == "scheduled" or (st.get("status") == "sent" and not st.get("link")))
               and k not in subs}
    for slug in waiting:
        c = camps[slug]
        for r in ytdlp_recent(cfg.get("tiktok_handle", "rvclips6"), cfg.get("max_age_hours", 6)):
            if r["id"] in known:
                continue
            if c.get("required_text") and not caption_has(r["link"], c["required_text"]):
                continue
            known.add(r["id"])
            cands.append({"key": f"live-{r['id']}", "campaign": c["name"], "link": r["link"],
                          "age_min": None if r["ts"] is None else round((now - r["ts"]) / 60), "source": "yt-dlp"})
    for c in cands:
        cap = next(x for x in camps.values() if x["name"] == c["campaign"]).get("pending_cap", 3)
        if pending.get(c["campaign"], 0) >= cap:
            notes.append(f"{c['key']}: skipped, {c['campaign']} already has {pending[c['campaign']]} pending (cap {cap})")
    cands = [c for c in cands if pending.get(c["campaign"], 0) < next(x for x in camps.values() if x["name"] == c["campaign"]).get("pending_cap", 3)]
    if not cands and not notes:
        print("NONE")
        return
    print(json.dumps({"candidates": cands, "notes": notes}, indent=1))


def mark(key, status, note):
    subs = load(SUBS, {})
    e = subs.get(key)
    if e is None:
        cfg = load(CFG, {})
        m = re.match(r"live-(\d+)", key)
        e = {"campaign": "", "link": f"https://www.tiktok.com/@{cfg.get('tiktok_handle', 'rvclips6')}/video/{m.group(1)}" if m else ""}
    if e.get("status") == "submitted" and status == "submitted":
        sys.exit(f"{key} already submitted; not marking again")
    e["status"] = status
    e["note"] = (e.get("note", "") + " | " if e.get("note") else "") + datetime.now().strftime("%Y-%m-%d %H:%M") + " sweeper: " + note
    subs[key] = e
    json.dump(subs, open(SUBS, "w"), indent=1)
    print(f"{key}: {status}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["find"]:
        find()
    elif a[:1] == ["mark"] and len(a) >= 3:
        mark(a[1], a[2], " ".join(a[3:]))
    else:
        sys.exit(__doc__)
