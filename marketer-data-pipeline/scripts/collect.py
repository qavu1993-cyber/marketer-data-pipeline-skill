"""Collect public facts about one website. Usage: python3 collect.py example.com [max_pages]

Reads the sitemap, opens each page once, saves raw/<today>/site.csv, and prints what
changed since the previous run. No login, no API key. Use it on a site you own or manage.
"""
import csv
import re
import sys
import time
from datetime import date
from html import unescape
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

PAUSE = 1  # seconds between requests; some hosts block fast ones
FIELDS = ["url", "status", "final_url", "noindex", "seconds", "bytes"]


def get(url):
    """Return (status, final_url, headers, body, seconds). Status 0 means no answer."""
    time.sleep(PAUSE)
    start = time.time()
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; site-check)"})
    try:
        with urlopen(request, timeout=30) as r:
            body = r.read()
            return r.status, r.geturl(), r.headers, body, time.time() - start
    except HTTPError as err:
        return err.code, err.geturl() or url, err.headers, b"", time.time() - start
    except (OSError, ValueError) as err:
        print(f"no answer: {url} ({err})")
        return 0, url, {}, b"", time.time() - start


def host(url):
    name = (urlsplit(url).hostname or "").lower()
    return name[4:] if name.startswith("www.") else name


def sitemap_pages(home):
    """Follow robots.txt and nested sitemaps. Return page URLs of this domain, in order."""
    base = "{0.scheme}://{0.netloc}".format(urlsplit(home))
    robots = get(base + "/robots.txt")[3].decode("utf-8", "replace")
    todo = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots) or [base + "/sitemap.xml"]
    pages, done = [], set()
    while todo and len(done) < 50:
        sitemap = todo.pop(0)
        if sitemap in done or host(sitemap) != host(home):
            continue
        done.add(sitemap)
        status, _, _, body, _ = get(sitemap)
        text = body.decode("utf-8", "replace")
        links = [unescape(u) for u in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?\s*([^<\]\s]+)", text)]
        print(f"sitemap {sitemap}: status {status}, {len(links)} links")
        if "<sitemapindex" in text:
            todo += links
        else:
            pages += [u for u in links if host(u) == host(home)]
    return list(dict.fromkeys(pages))


def check(url):
    status, final, headers, body, seconds = get(url)
    html = body.decode("utf-8", "replace")
    robots = " ".join(re.findall(r"(?i)<meta[^>]+name=[\"']robots[\"'][^>]*>", html))
    noindex = "noindex" in (robots + " " + (headers.get("X-Robots-Tag") or "")).lower()
    return {"url": url, "status": status, "final_url": final,
            "noindex": "yes" if noindex else "no",
            "seconds": f"{seconds:.2f}", "bytes": len(body)}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return {row["url"]: row for row in csv.DictReader(f)}


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python3 collect.py example.com [max_pages]")
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    target = Path("raw") / date.today().isoformat() / "site.csv"
    if target.exists():
        raise SystemExit(f"{target} already exists. Raw files are never overwritten.")

    domain = sys.argv[1]
    status, home, _, _, _ = get(domain if "://" in domain else "https://" + domain)
    if status != 200:
        raise SystemExit(f"{domain} answered {status}. Nothing saved.")
    pages = sitemap_pages(home) or [home]
    if len(pages) > limit:
        print(f"WARNING: {len(pages)} pages found, only the first {limit} are checked")
    rows = [check(url) for url in pages[:limit]]

    older = sorted(p for p in Path("raw").glob("*/site.csv"))
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, FIELDS)
        out.writeheader()
        out.writerows(rows)

    print(f"{target}: {len(rows)} pages")
    for row in rows:
        if row["status"] != 200 or row["noindex"] == "yes" or row["final_url"] != row["url"]:
            print(f"look at: {row['url']} status {row['status']}, "
                  f"noindex {row['noindex']}, ends at {row['final_url']}")
    if not older:
        print("first run: nothing to compare with yet")
        return
    before, now = read(older[-1]), read(target)
    print(f"compared with {older[-1]}")
    for url in now:
        if url not in before:
            print(f"new: {url}")
            continue
        for field in ("status", "noindex", "final_url"):
            if before[url][field] != now[url][field]:
                print(f"changed: {url} {field} {before[url][field]} -> {now[url][field]}")
    for url in before:
        if url not in now:
            print(f"not in this run: {url}")


if __name__ == "__main__":
    main()
