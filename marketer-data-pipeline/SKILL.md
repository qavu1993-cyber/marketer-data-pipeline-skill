---
name: marketer-data-pipeline
description: Set up and run a small data pipeline for a marketer who does not write code. One question, three folders (raw, clean, report) and two short Python scripts, with checks before anyone trusts a number. Compares a long window with a short one, so a sudden drop cannot hide inside a 28-day total. Use when the user says "/marketer-data-pipeline", "set up a data pipeline", "track my search data every week", "did something change this week", or hands over CSV exports from Search Console, Bing Webmaster Tools, ads or analytics to compare over time.
---

# marketer-data-pipeline: three folders, two scripts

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

## Step 1: one question

Ask for the one question the pipeline must answer, for example "Did something change this week,
and where?". Then agree on one source to start with. Add more sources only after the first one
works. If a source has no export and you can only count things by hand, label it as rough.

## Step 2: three folders

```
search-data/
├── raw/2026-12-20/daily.csv   what the source gave, one folder per export date
├── clean/daily.csv            one date format, real numbers, no duplicates
└── report/                    the part the user reads
```

Name raw folders `YYYY-MM-DD`. `clean.py` takes the last one in name order. Keep every export,
even in weeks when nobody looks at it.

## Step 3: two scripts

Copy `scripts/clean.py` and `scripts/report.py` into the pipeline folder and run them from there:

```
python3 clean.py
python3 report.py
```

- They use only the Python standard library.
- `clean.py` expects the columns `date,clicks,impressions`, with dates as `YYYY-MM-DD`. Adapt the
  column names and date format to the real export. Read the file's header first, don't guess.
- `report.py` compares the last 4 rows with the 4 rows before them. Change `DAYS` to fit the
  question.
- `report.py` counts rows, not calendar days. Check that no date is missing in the window first.
- Explain each part of the code in plain words. If the user can't explain a line back, explain
  it again or make it simpler.

## Step 4: two windows

Always show both:

- **Long window** (28 days against the 28 before, when there is enough data): how we are doing.
- **Short window** (the last few days against the same number of days before): did something break.

Show the daily rows too when the two windows disagree. Small numbers jump around, so give the
real counts next to every percentage. The newest days in Search Console can still change, so
don't raise an alarm on the last two rows alone.

## Step 5: five checks before you report

1. Does the number of rows match the source?
2. Were any rows rejected, and why?
3. Do both sides of the comparison have the same number of days?
4. Open a few rows by hand. Do they match the original screen? Ask the user to check this one
   if you can't see the screen.
5. Is there a second window, or a second source, that disagrees?

If a check fails or was skipped, say it at the top of the report.

## Step 6: the report

Save it as `report/YYYY-MM-DD.md`. Keep it to one page:

- **Answer** to the question, in one or two sentences.
- **Numbers:** long window, short window, with dates and counts.
- **Checks:** which of the five passed.
- **Possible causes**, only if something changed. For each one: what was checked, and what
  would prove it wrong. Write "not known yet" when that is the truth.
- **What to look at next**, for the user to decide.

## Try it on the example

`example/raw/` holds 28 days of made-up numbers. From a copy of the `example` folder with the two
scripts inside, the result should be:

```
2026-12-01 to 2026-12-04: 4000
2026-12-05 to 2026-12-08: 400
change: -90%
```

The 28-day total is 24,400. Against a normal 28,000 it is only 13% lower. Both numbers are
correct. Only the short window shows that something broke.
