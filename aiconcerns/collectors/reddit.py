"""Reddit via the Arctic Shift archive (https://arctic-shift.photon-reddit.com), no API key.

Reddit's own API needs pre-approved OAuth apps now; Arctic Shift mirrors public posts and
comments for research. Flow: search posts in Polish subreddits for each keyword → keep the
most-discussed ones → pull each post's full comment tree. Self-post text is kept as a 'post'.
"""
from __future__ import annotations

import datetime as dt
import sqlite3

from ..db import log, upsert_items
from ..textclean import anonymise
from ._http import Fetcher

API = "https://arctic-shift.photon-reddit.com/api/"
GONE = {"", "[deleted]", "[removed]", "[usunięty]"}


def _ok(d: dict) -> bool:
    return isinstance(d, dict) and d.get("data") is not None and not d.get("error")


def _iso(ts) -> str:
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).isoformat(timespec="seconds")


def _years(start: str, end: str) -> list[tuple[str, str]]:
    """Yearly windows, newest first: Arctic Shift full-text search times out on long ranges."""
    a, b = dt.date.fromisoformat(start), dt.date.fromisoformat(end) + dt.timedelta(days=1)
    out = []
    while b > a:
        lo = max(a, dt.date(b.year if b.month > 1 or b.day > 1 else b.year - 1, 1, 1))
        out.append((lo.isoformat(), b.isoformat()))
        b = lo
    return out


def _search_posts(f: Fetcher, sub: str, kw: str, cfg: dict, failed: list) -> list[dict]:
    """Posts matching kw. Queries that keep timing out are skipped (and reported), not fatal:
    successes are cached, so a later rerun only retries the gaps."""
    rd = cfg["sources"]["reddit"]
    out = []
    for after, before in _years(cfg["date_range"]["start"], cfg["date_range"]["end"]):
        n = 0
        while n < rd["max_posts_per_query"]:
            try:
                d = f.get(API + "posts/search", {
                    "subreddit": sub, "query": kw, "after": after, "before": before,
                    "limit": 100, "sort": "desc",
                    "fields": "id,title,selftext,num_comments,score,created_utc,subreddit",
                }, ok=_ok)
            except RuntimeError as e:
                failed.append(f"r/{sub} '{kw}' {after[:4]}")
                print(f"    skipped r/{sub} '{kw}' {after}..{before}: {str(e)[:80]}")
                break
            page = d["data"]
            out += page
            n += len(page)
            if len(page) < 100:
                break
            before = str(int(min(p["created_utc"] for p in page)))
    return out


def _walk(nodes: list, post: dict, ctx: str, rows: list) -> None:
    for n in nodes:
        if n.get("kind") != "t1":
            continue
        c = n["data"]
        body = (c.get("body") or "").strip()
        if body not in GONE and c.get("author") != "AutoModerator":
            rows.append({
                "id": f"reddit:{c['id']}",
                "source": "reddit",
                "url": f"https://www.reddit.com/r/{post['subreddit']}/comments/{post['id']}/_/{c['id']}/",
                "parent_context": ctx,
                "parent_id": f"reddit:{post['id']}",
                "kind": "comment" if (c.get("depth") or 0) == 0 else "reply",
                "text": anonymise(body),
                "created_at": _iso(c["created_utc"]),
                "engagement": max(0, int(c.get("score") or 0)),
            })
        rep = c.get("replies")
        if isinstance(rep, dict):
            _walk(rep.get("data", {}).get("children", []), post, ctx, rows)


def collect(con: sqlite3.Connection, cfg: dict) -> None:
    rd = cfg["sources"]["reddit"]
    keywords = rd.get("keywords") or cfg["keywords"]
    f = Fetcher("reddit", min_interval=rd.get("min_interval_s", 1.5), max_attempts=5)
    failed: list[str] = []

    posts: dict[str, dict] = {}
    for sub in rd["subreddits"]:
        n0 = len(posts)
        for kw in keywords:
            for p in _search_posts(f, sub, kw, cfg, failed):
                posts.setdefault(p["id"], p)
        print(f"  r/{sub}: {len(posts) - n0} new matching posts")
    chosen = sorted((p for p in posts.values() if p["num_comments"] >= rd["min_comments"]),
                    key=lambda p: -p["num_comments"])[: rd["max_posts"]]

    total = 0
    for p in chosen:
        ctx = f"{p['title']} — r/{p['subreddit']}"
        rows = []
        self_text = (p.get("selftext") or "").strip()
        if self_text not in GONE:
            rows.append({
                "id": f"reddit:{p['id']}", "source": "reddit",
                "url": f"https://www.reddit.com/r/{p['subreddit']}/comments/{p['id']}/",
                "parent_context": f"r/{p['subreddit']}", "parent_id": f"reddit:{p['id']}",
                "kind": "post", "text": anonymise(f"{p['title']}\n{self_text}"),
                "created_at": _iso(p["created_utc"]),
                "engagement": max(0, int(p.get("score") or 0)),
            })
        try:
            d = f.get(API + "comments/tree", {"link_id": f"t3_{p['id']}",
                                              "limit": rd["max_comments_per_post"]}, ok=_ok)
            _walk(d["data"], p, ctx, rows)
        except RuntimeError as e:
            failed.append(f"tree {p['id']}")
            print(f"    skipped comments of {p['id']}: {str(e)[:80]}")
        rows = [r for r in rows if r["text"]]
        total += upsert_items(con, rows)
        print(f"  {p['id']}: {len(rows):5d} texts  | {ctx[:80]}")
    log(con, "reddit", f"subreddits={len(rd['subreddits'])} matched_posts={len(posts)} "
                       f"posts={len(chosen)} items={total} api_calls={f.calls} cached_calls={f.cached_calls} "
                       f"failed_requests={len(failed)}" + (" (rerun collect to retry them)" if failed else ""))
