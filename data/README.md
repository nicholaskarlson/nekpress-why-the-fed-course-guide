# Data

Small files, one row per figure, each with its source and pages. Where a
figure was first read for the book, the book's ledger row is given
(`EH1-...`, in the book's `research/FACTS_LEDGER.csv`).

| File | Module | What it holds |
| --- | --- | --- |
| `m00_crisis_losses.csv` | 0 | Median output losses around banking crises, Laeven and Valencia (2026) |
| `m01_model_bank.csv` | 1 | The made-up country bank of the book's Chapter 1 box |
| `m01_knickerbocker.csv` | 1 | The run on the Knickerbocker Trust Company, 22 October 1907 |
| `m01_svb_2023.csv` | 1 | Silicon Valley Bank's deposit outflows, from the Federal Reserve's 2023 review |

The programs in `code/` hold the same inputs as constants, and the tests
check that the two agree. Licence: CC BY 4.0. Records of 1907 and United
States government works are in the public domain.
