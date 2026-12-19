# TikTok Scraper

Get TikTok videos, comments, transcripts, hashtags and search results as a CSV file for Excel or as JSON.

A small Python program for public TikTok data. Give it an account, a hashtag, a search or a link, and it writes everything into a file. There is no browser, login or proxy to set up.

## Start

1. Download [tiktok_scraper.py](https://raw.githubusercontent.com/socialrows/tiktok-scraper/main/tiktok_scraper.py). It needs Python 3.9 or newer and no other packages.
2. Create a free key at [socialrows.com](https://socialrows.com/dashboard/api-keys). 100 requests are free, no card needed.
3. Open the file and put your key where it says `YOUR_API_KEY`. Or set it as `SOCIALROWS_API_KEY`, that is safer if you share your code.

Then try it:

**Which videos of a competitor did best?**

```
python tiktok_scraper.py videos nasa maya.runs --most 100 --out videos.csv
```

**What do people ask under a video?**

```
python tiktok_scraper.py comments https://www.tiktok.com/@nasa/video/7718139637323058445 --most 200 --out comments.csv
```

**What is said in a video?**

```
python tiktok_scraper.py transcript https://www.tiktok.com/@nasa/video/7718139637323058445
```

## What you get

Real rows from `videos nasa`, shortened. The file has more columns, such as the link of every row.

| published_at | view_count | like_count | comment_count | caption |
|---|---|---|---|---|
| 2026-12-14 | 210,211 | 6,392 | 248 | 2026 is one for the history books 🥹💫 #NASA #2026recap #yearinreview |
| 2026-12-11 | 551,901 | 32,593 | 1,170 | Another huge week of discovery and progress at @NASA! 🌌 NASA’s Nancy G |
| 2026-12-07 | 4,839,160 | 880,144 | 11,954 | A new era of space exploration begins. Meet the universe through the e |

## Commands

| Command | You give it | You get | Credits per page |
|---|---|---|---|
| `videos` | username | Latest videos of an account with views, likes, shares and saves | 1 |
| `comments` | link | Comments on a video | 1 |
| `transcript` | link | The spoken words of a video | 1 |
| `hashtag` | hashtag | Videos with a hashtag | 1 |
| `search` | words | Videos that match words | 1 |
| `profile` | username | Followers, likes, videos and bio | 1 |
| `followers` | username | Accounts that follow someone | 1 |
| `shop` | words | TikTok Shop products with price, rating and units sold | 2 |

You can give several at once, with spaces between them.

- `--most 200`: how many rows you want per target, 50 if you leave it out
- `--out file.csv`: `.csv` opens in Excel, `.json` has everything. Without it the result is printed
- `--country DE`: two letters, the United States if you leave it out

## In your own code

```python
from tiktok_scraper import save, scrape

rows = scrape("videos", "nasa", most=100)
save(rows, "results.csv")
```

Every row is a dictionary with the same names on every platform, such as `like_count`, `published_at` and `content_url`.

## In Claude, Codex or Cursor

You can also just ask your assistant. One command connects it:

```
npx -y socialrows-tiktok-scraper-mcp install claude
```

Use `codex` or `cursor` instead of `claude` if you like. Then ask: "What is trending on TikTok in Germany right now?" [More about it](https://socialrows.com/tiktok-mcp)

## Good to know

- **What does it cost?** 100 requests are free. After that you buy credits once, from $49 for 25,000, and they never expire. Failed and empty requests are free. [Prices](https://socialrows.com/pricing)
- **What does it read?** Only what everybody can see. Private accounts and deleted content don't work.
- **May I use the data?** Public posts can still contain personal data and other people's work. Please respect the law and the rules that apply to you.
- **Something doesn't work?** [Open an issue](https://github.com/socialrows/tiktok-scraper/issues) or write to hello@socialrows.com.

More: [all endpoints](https://socialrows.com/tiktok-api), [documentation](https://socialrows.com/docs)

The program is free to use under the MIT license. The data comes from the [SocialRows](https://socialrows.com) API. Not affiliated with the platforms named here.
