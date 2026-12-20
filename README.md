# The Basin Brief

A weekly, four-minute read on Western Canada's oil and gas industry: prices, drilling, deals and pipelines, from public data. Written by Ben.

**Read it:** open `index.html`, or visit the GitHub Pages site once it's live.

## What's here

| Path | What it is |
|---|---|
| `index.html` | Home page and archive |
| `about.html` | About the newsletter and its sources |
| `issues/` | One page per issue, named by publish date |
| `data/` | The raw data behind each issue (for example, every new AER well licence that week) |
| `scripts/aer_licences.py` | Parses the Alberta Energy Regulator's ST1 daily licence lists and tallies new licences by play and company |

## Licence data

```
python scripts/aer_licences.py WELLSMON.TXT WELLSTUE.TXT WELLSWED.TXT WELLSTHU.TXT WELLSFRI.TXT --out data/licences.tsv
```

Daily files come from the AER: https://www.aer.ca/data-and-performance-reports/statistical-reports/st1

## Adding an issue

1. Add `issues/YYYY-MM-DD.html` (copy the last issue as a template).
2. Add it to the `issues` list near the bottom of `index.html` and update the "Latest" block.
3. Commit and push. GitHub Pages republishes on its own.

Nothing here is investment advice.
