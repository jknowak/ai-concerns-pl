"""Shared polite JSON GET for keyless public APIs: disk cache, throttle, backoff.

Error responses are never cached, so a rate-limited run can simply be re-run.
"""
from __future__ import annotations

import time

import requests

from ..cache import cached

USER_AGENT = "ai-concerns-pl/0.2 (research; Polish public opinion on AI)"


class Fetcher:
    def __init__(self, namespace: str, min_interval: float = 1.0, max_attempts: int = 8):
        self.namespace = namespace
        self.min_interval = min_interval
        self.max_attempts = max_attempts
        self.calls = 0
        self.cached_calls = 0
        self._last = 0.0
        self._session = requests.Session()
        self._session.headers["User-Agent"] = USER_AGENT

    def _wait_turn(self) -> None:
        dt = time.monotonic() - self._last
        if dt < self.min_interval:
            time.sleep(self.min_interval - dt)
        self._last = time.monotonic()

    def get(self, url: str, params: dict, ok=lambda d: True) -> dict:
        """GET url?params as JSON. `ok(data)` lets a source flag a 200 that is really an error."""
        def fetch():
            for attempt in range(self.max_attempts):
                self._wait_turn()
                try:
                    r = self._session.get(url, params=params, timeout=60)
                except requests.RequestException as e:
                    err = str(e)[:200]
                    print(f"    {self.namespace}: retry {attempt + 1} ({err})")
                    time.sleep(min(60, 2 ** attempt))
                    continue
                else:
                    err = ""
                    if r.status_code == 200:
                        try:
                            d = r.json()
                        except ValueError:
                            d, err = None, "invalid JSON"
                        if d is not None and ok(d):
                            return d
                        if d is not None:
                            err = str(d.get("error") or d)[:200]
                    elif r.status_code in (400, 401, 403, 404):  # not transient; retrying won't help
                        raise RuntimeError(f"{self.namespace} {r.status_code}: {r.text[:300]}")
                    else:
                        err = f"HTTP {r.status_code}"
                    # rate limited: honour the server's reset hint when it gives a sane one
                    reset = r.headers.get("x-ratelimit-reset") or r.headers.get("retry-after") or ""
                    if (r.status_code == 429 or "many requests" in err.lower()) and reset.isdigit() \
                            and int(reset) <= 120:
                        print(f"    {self.namespace}: rate limited, waiting {int(reset) + 1}s")
                        time.sleep(int(reset) + 1)
                        continue
                print(f"    {self.namespace}: retry {attempt + 1} ({err})")
                time.sleep(min(60, 2 ** attempt))
            raise RuntimeError(f"{self.namespace}: retries exhausted for {url}")

        data, was_cached = cached(self.namespace, url, params, fetch)
        if was_cached:
            self.cached_calls += 1
        else:
            self.calls += 1
        return data
