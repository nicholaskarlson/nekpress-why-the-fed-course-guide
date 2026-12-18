# Data

Small files, one row per figure, each with its source and pages. Where a
figure was first read for the book, the book's ledger row is given
(`EH1-...`, in the book's `research/FACTS_LEDGER.csv`).

Files read by the programs have a `key` column, a `value` column (or a
`date` column) and a `unit`. The programs look figures up by key, never
by row number, so a row can be added without breaking them
(`code/python/guide_data.py`, `code/r/guide_data.R`).

| File | Module | What it holds |
| --- | --- | --- |
| `m00_crisis_losses.csv` | 0 | Median output losses around banking crises, Laeven and Valencia (2026) |
| `m01_model_bank.csv` | 1 | The made-up country bank of the book's Chapter 1 box |
| `m01_knickerbocker.csv` | 1 | The run on the Knickerbocker Trust Company, 22 October 1907 |
| `m01_svb_2023.csv` | 1 | Silicon Valley Bank's deposit outflows, from the Federal Reserve's 2023 review |
| `m02_reserves_1907.csv` | 2 | The Comptroller's count of national bank reserves, 22 August 1907, and the Treasury's deposits |
| `m03_clearing_1907.csv` | 3 | New York's loan certificates, 1907–08, and Andrew's national figures |
| `m03_dates_1907.csv` | 3 | The dates in the New York committee's report |

The tests check that the files reproduce the figures their sources print
(for example, the Comptroller's own 26.18 and 25.46 per cent). Licence:
CC BY 4.0. Records of 1907 and United States government works are in the
public domain.
