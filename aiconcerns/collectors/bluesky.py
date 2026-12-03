"""Bluesky public AppView (api.bsky.app), no account needed.

Flow: searchPosts per keyword with lang=pl → keep hits → for the most-replied-to hits, pull the
reply thread (that is where lay reactions to news links live).

Unauthenticated search refuses cursor pagination (403), so instead of paging we slice the date
range into windows and take the first page (≤100 posts) of each window.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import sqlite3

from ..db import log, upsert_items
from ..textclean import anonymise
from ._http import Fetcher

API = "https://api.bsky.app/xrpc/"


def _hid(uri: str) -> str:
    # at:// URIs embed the author's DID; keep ids opaque (the url still links the public post)
    return "bluesky:" + hashlib.sha1(uri.encode()).hexdigest()[:20]


def _url(uri: str) -> str:
    did, _, rkey = uri.removeprefix("at://").partition("/app.bsky.feed.post/")
    return f"https://bsky.app/profile/{did}/post/{rkey}"


def _context(post: dict) -> str:
    emb = (post.get("record", {}).get("embed") or {}).get("external") or {}
    return emb.get("title") or anonymise(post["record"].get("text", ""))[:120] or "(wątek Bluesky)"


def _row(post: dict, root_uri: str, ctx: str, kind: str) -> dict:
    rec = post.get("record", {})
    return {
        "id": _hid(post["uri"]),
        "source": "bluesky",
        "url": _url(post["uri"]),
        "parent_context": ctx,
        "parent_id": _hid(root_uri),
        "kind": kind,
        "text": anonymise(rec.get("text", "")),
        "created_at": rec.get("createdAt"),
        "engagement": int(post.get("likeCount") or 0),
    }


def _thread(node: dict, root_uri: str, ctx: str, rows: list, cap: int) -> None:
    for r in node.get("replies") or []:
        if len(rows) >= cap or not r.get("$type", "").endswith("threadViewPost"):
            continue
        rows.append(_row(r["post"], root_uri, ctx, "reply"))
        _thread(r, root_uri, ctx, rows, cap)


def _windows(start: str, end: str, days: int) -> list[tuple[str, str]]:
    a, b = dt.date.fromisoformat(start), dt.date.fromisoformat(end) + dt.timedelta(days=1)
    out = []
    while a < b:
        nxt = min(a + dt.timedelta(days=days), b)
        out.append((a.isoformat(), nxt.isoformat()))
        a = nxt
    return out


def collect(con: sqlite3.Connection, cfg: dict) -> None:
    bs = cfg["sources"]["bluesky"]
    keywords = bs.get("keywords") or cfg["keywords"]
    f = Fetcher("bluesky", min_interval=bs.get("min_interval_s", 0.5))
    windows = _windows(cfg["date_range"]["start"], cfg["date_range"]["end"], bs["window_days"])

    hits: dict[str, dict] = {}
    for kw in keywords:
        n0 = len(hits)
        for since, until in windows:
            d = f.get(API + "app.bsky.feed.searchPosts",
                      {"q": kw, "lang": "pl", "sort": bs["sort"], "limit": 100,
                       "since": f"{since}T00:00:00Z", "until": f"{until}T00:00:00Z"},
                      ok=lambda d: "posts" in d)
            for p in d["posts"]:
                hits.setdefault(p["uri"], p)
        print(f"  '{kw}': {len(hits) - n0} new posts")

    rows = []
    for p in hits.values():
        root = ((p["record"].get("reply") or {}).get("root") or {}).get("uri") or p["uri"]
        kind = "reply" if root != p["uri"] else "post"
        rows.append(_row(p, root, _context(p) if kind == "post" else "(odpowiedź w wątku Bluesky)", kind))

    threads = sorted((p for p in hits.values()
                      if not p["record"].get("reply")  # roots only, so parent_id is the true thread
                      and (p.get("replyCount") or 0) >= bs["min_replies_for_thread"]),
                     key=lambda p: -(p.get("replyCount") or 0))[: bs["max_threads"]]
    for p in threads:
        d = f.get(API + "app.bsky.feed.getPostThread", {"uri": p["uri"], "depth": 10, "parentHeight": 0},
                  ok=lambda d: "thread" in d)
        _thread(d["thread"], p["uri"], _context(p), rows, len(rows) + bs["max_replies_per_thread"])

    rows = [r for r in rows if r["text"]]
    total = upsert_items(con, rows)
    log(con, "bluesky", f"keywords={len(keywords)} search_hits={len(hits)} threads={len(threads)} "
                        f"items={total} api_calls={f.calls} cached_calls={f.cached_calls}")
