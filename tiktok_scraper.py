"""TikTok Scraper: get TikTok videos, comments, transcripts, hashtags and search results as a CSV file for Excel or as JSON.

python tiktok_scraper.py videos nasa maya.runs --most 100 --out videos.csv
python tiktok_scraper.py comments https://www.tiktok.com/@nasa/video/7718139637323058445 --most 200 --out comments.csv
python tiktok_scraper.py transcript https://www.tiktok.com/@nasa/video/7718139637323058445

Needs Python 3.9 or newer and no other packages.
"""
import argparse
import csv
import json
import os
import sys
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API_KEY = os.getenv("SOCIALROWS_API_KEY") or "YOUR_API_KEY"  # free at https://socialrows.com/dashboard/api-keys

COMMANDS = {  # name: (endpoint, option, what you get)
    "videos": ("tiktok/posts", "username", "Latest videos of an account with views, likes, shares and saves"),
    "comments": ("tiktok/comments", "url", "Comments on a video"),
    "transcript": ("tiktok/transcript", "url", "The spoken words of a video"),
    "hashtag": ("tiktok/hashtag", "hashtag", "Videos with a hashtag"),
    "search": ("tiktok/search", "query", "Videos that match words"),
    "profile": ("tiktok/profile", "username", "Followers, likes, videos and bio"),
    "followers": ("tiktok/followers", "username", "Accounts that follow someone"),
    "shop": ("tiktok/shop/search", "query", "TikTok Shop products with price, rating and units sold"),
}


def get(endpoint, **options):
    """One page of results."""
    query = urlencode({k: v for k, v in options.items() if v})
    request = Request(f"https://api.socialrows.com/v1/{endpoint}?{query}", headers={"X-API-Key": API_KEY, "User-Agent": "tiktok-scraper"})
    try:
        with urlopen(request, timeout=120) as response:
            return json.load(response)
    except HTTPError as e:
        raise RuntimeError(json.load(e)["error"]["message"]) from None


def scrape(command, target, most=50, **options):
    """Loads page after page until there are enough rows."""
    endpoint, option, _ = COMMANDS[command]
    rows, cursor = {}, None
    while len(rows) < most:
        page, before = get(endpoint, cursor=cursor, **{**options, option: target}), len(rows)
        for row in page["data"]:
            rows.setdefault(next((v for k, v in row.items() if k.endswith("_id") and v), len(rows)), row)
        cursor = page["next_cursor"]
        if not cursor or len(rows) == before:
            break
    return list(rows.values())[:most]


def save(rows, file):
    """A .json file has everything, a .csv file opens in Excel."""
    if file.endswith(".json"):
        with open(file, "w", encoding="utf8") as f:
            json.dump(rows, f, indent=2, ensure_ascii=False)
        return
    columns = [c for c in dict.fromkeys(k for row in rows for k in row) if any(row.get(c) for row in rows)]
    with open(file, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, columns)
        writer.writeheader()
        writer.writerows({c: row.get(c) for c in columns} for row in rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, epilog="commands:\n" + "\n".join(f"  {n:<12}{c[2]}, give it a {c[1]}" for n, c in COMMANDS.items()))
    parser.add_argument("command", choices=COMMANDS, metavar="command")
    parser.add_argument("targets", nargs="+", help="one or more, with spaces between them")
    parser.add_argument("--most", type=int, default=50, help="rows per target, 50 if you leave it out")
    parser.add_argument("--out", help="a .csv or .json file")
    parser.add_argument("--country", help="two letters, such as US or DE")
    args = vars(parser.parse_args())
    command, targets, out, results = args.pop("command"), args.pop("targets"), args.pop("out"), []
    for target in targets:
        try:
            results += scrape(command, target, **args)
        except RuntimeError as e:
            print(f"{target}: {e}", file=sys.stderr)
    if out and results:
        save(results, out)
        print(f"{len(results)} rows saved to {out}")
    else:
        print(json.dumps(results, indent=2))
