---
name: marketer-data-pipeline
description: Set up and run a small data pipeline for a marketer who does not write code. Works best from one domain, and the agent collects the data itself. A CSV export is optional. One question, three folders (raw, clean, report) and short Python scripts, with checks before anyone trusts a number. Compares a long window with a short one, so a sudden drop cannot hide inside a 28-day total. Use when the user says "/marketer-data-pipeline", "set up a data pipeline", "track my search data every week", "did something change this week", gives a domain to watch, or hands over CSV exports from Search Console, Bing Webmaster Tools, ads or analytics to compare over time.
---

# marketer-data-pipeline: one domain, three folders

The user knows marketing, not code. They decide the question and the logic. You write the code,
run it, and explain it in plain words. The job is not a dashboard. The job is to answer one
question with a number the user can trust.

## Hard rules

1. **Never edit, rename or delete anything in `raw/`.** If an export has different column names
   or date formats, change `clean.py`, not the file.
2. **Never drop a row quietly.** Print every rejected row with its line number and the reason.
3. **Never invent or fill in a number.** A missing day stays missing, and you say so.
4. **Never state a cause as a fact** because two things happened at the same time.
5. **Report only.** Don't change the user's website, ads or settings because of a number.
6. **Keep data private.** Don't upload exports or commit them to a public repo. Leave out
   personal data (names, emails, phone numbers) unless the question needs it.

## Step 1: one domain, one question

**Ask for the domain first.** It is the best input: the user types one thing, and you do the
collecting. Don't ask for a CSV. Making one is work, and that work is what this skill removes. If
the user already has a CSV, or the source can't be reached from the domain, use the CSV.

The domain must be a site the user owns or manages.

Then ask for the one question the pipeline must answer, for example "Did something change this week,
and where?". Start with the sources in Step 3 that you can
reach, and say which ones you can't. If you can only count things by hand, label it as rough.

## Step 2: three folders

```
search-data/
├── raw/2026-12-20/            what the sources gave, one folder per collection date
│   ├── site.csv               public facts about the pages, from the domain
│   └── daily.csv              clicks and impressions per day
├── clean/daily.csv            one date format, real numbers, no duplicates
└── report/                    the part the user reads
```

Name raw folders `YYYY-MM-DD`. `clean.py` takes the newest folder that has a `daily.csv`. Keep every run,
even in weeks when nobody looks at it.

## Step 3: collect from the domain

Copy the files in `scripts/` into the pipeline folder and run everything from there.

**Public facts, no login:**

```
python3 collect.py example.com
```

It reads the sitemap, opens each page once, and saves `raw/<today>/site.csv` with status, final
address, noindex, response time and size. From the second run it prints what changed. It stops at
100 pages unless you pass another number. One response time is noise: run it again before you call
a page slow. If many pages answer 403 or 429, the host is blocking you. Stop and say so.

**Clicks and impressions, from Google Search Console.** A domain alone can't show these: they are
private to the site owner. If you have a browser tool and the user is signed in, open this
read-only (a URL-prefix property uses `resource_id=https://example.com/` instead):

```
https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain:example.com&num_of_days=28
```

Read the rows by day and save them as `raw/<today>/daily.csv` with `date,clicks,impressions`.
Compare your sum with the totals on the screen. Change nothing in Search Console. Never ask for a
password. Without a browser tool or a sign-in, offer the CSV export as the fallback, or go on with
`site.csv` alone and say that search traffic was not measured.

**Other search engines:** a `site:example.com` search shows roughly which pages are indexed. Only
count what you can see, and label it as rough.

## Step 4: clean and compare

```
python3 clean.py
python3 report.py
```

- Skip this step if there is no `daily.csv`.
- All scripts use only the Python standard library.
- `clean.py` expects the columns `date,clicks,impressions`, with dates as `YYYY-MM-DD`. Adapt the
  column names and date format to the real export. Read the file's header first, don't guess.
- `report.py` compares the last 4 rows with the 4 rows before them. Change `DAYS` to fit the
  question.
- `report.py` counts rows, not calendar days. Check that no date is missing in the window first.
- Explain each part of the code in plain words. If the user can't explain a line back, explain
  it again or make it simpler.

## Step 5: two windows

Always show both:

- **Long window** (28 days against the 28 before, when there is enough data): how we are doing.
- **Short window** (the last few days against the same number of days before): did something break.

Show the daily rows too when the two windows disagree. Small numbers jump around, so give the
real counts next to every percentage. The newest days in Search Console can still change, so
don't raise an alarm on the last two rows alone.

## Step 6: five checks before you report

1. Does the number of rows match the source?
2. Were any rows rejected, and why?
3. Do both sides of the comparison have the same number of days?
4. Open a few rows by hand. Do they match the original screen? Ask the user to check this one
   if you can't see the screen.
5. Is there a second window, or a second source, that disagrees?

If a check fails or was skipped, say it at the top of the report.

## Step 7: the report

Save it as `report/YYYY-MM-DD.md`. Keep it to one page:

- **Answer** to the question, in one or two sentences.
- **Numbers:** long window, short window, with dates and counts.
- **Checks:** which of the five passed.
- **Possible causes**, only if something changed. For each one: what was checked, and what
  would prove it wrong. Write "not known yet" when that is the truth.
- **What to look at next**, for the user to decide.

## Try it on the example

`example/raw/` holds 28 days of made-up numbers. From a copy of the `example` folder with
`clean.py` and `report.py` inside, the result should be:

```
2026-12-01 to 2026-12-04: 4000
2026-12-05 to 2026-12-08: 400
change: -90%
```

The 28-day total is 24,400. Against a normal 28,000 it is only 13% lower. Both numbers are
correct. Only the short window shows that something broke.
