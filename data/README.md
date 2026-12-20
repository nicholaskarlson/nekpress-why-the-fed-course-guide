# Data

Small files, one row per figure, each with its source and pages. Where a
figure was first read for the book, the book's ledger row is given
(`EH1-...`, in the book's `research/FACTS_LEDGER.csv`).

Files read by the programs have a `key` column and either a `value`
column with a `unit`, or several named columns of values (read row by
row). The programs look figures up by key, never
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
| `m04_boe_1907.csv` | 4 | The Bank of England's rate, gold and reserve proportion, autumn 1907, from its answers to the commission |
| `m05_governance.csv` | 5 | Four features of the 1912 plan and the 1913 law, each coded by the theory of regulation it fits |
| `m05_accounts.csv` | 5 | The accounts of the meeting on the island, with their dates |
| `m06_earnings_rules.csv` | 6 | Section 7 in three versions (House bill, Senate bill, the law): dividend, surplus and the division of the rest |
| `m07_votes_1913.csv` | 7 | The three votes on the bill, 1913: Glass's two counts and the *Congressional Record*'s final count |
| `m07_h41_2026.csv` | 7 | Collateral held against Federal Reserve notes, H.4.1 table 7, Wednesday 16 December 2026 (millions of dollars) |
| `m08_discount_rates_1914.csv` | 8, 9 | Each Reserve Bank's discount rates on 16 November 1914 and 1 January 1915, for paper of over 60 to 90 days and for live-stock and agricultural paper (First Annual Report, Exhibit M) |
| `m08_reserve_banks.csv` | 8, 9, 11 | Each Reserve Bank's total resources and capital paid in, 31 December 1914 (thousands of dollars), and total assets and capital paid in, 16 December 2026 (millions of dollars) |
| `m08_totals.csv` | 8 | The printed system totals for both dates; the Board's first rate decision of 1914; the primary credit rate in December 2026 |
| `m09_farm_paper_1914.csv` | 9 | The Act's farm rules, Regulation No. 5's limit, the committee's guess, and today's seasonal credit terms |
| `m09_seasonal_credit.csv` | 9 | The Federal Reserve's seasonal credit outstanding, every Wednesday from 3 January 2024 to 16 December 2026 (millions of dollars; FRED WLCFLSECL, from H.4.1) |
| `m10_poll_district5.csv` | 10 | First, second and third choices by state for Richmond, Baltimore, Washington, Pittsburgh and New York, with each state's totals: the six state tables of District No. 5 (Senate Document 485, pp. 352–355) |
| `m10_district5_first.csv` | 10, 11 | The district table of first choices for District No. 5 (Senate Document 485, p. 349) |
| `m10_committee.csv` | 10, 11 | The committee's loans and balances (statement of 10 April 1914, p. 25), its figure for Cincinnati (p. 24), Newcomer's letters (Washington hearing, pp. 715–716) and the district's national banks (*Decision*, p. 5) |
| `m11_poll_district9.csv` | 11 | First choices in District No. 9, by state column (Senate Document 485, p. 350) |
| `m11_ladder.csv` | 11 | First, second and third choices in Minnesota, Montana and North Dakota for the Twin Cities and Chicago (pp. 353–354) |
| `m11_accounts_1914.csv` | 11 | The Minneapolis brief's Chart I: accounts on the Minneapolis banks' books, 15 January 1914, by state (p. 235) |
| `m11_other.csv` | 11 | Iowa's first choices (p. 349), Rounds's figures for his Des Moines bank (Chicago hearing, p. 1340), and the committee's counts for District No. 9 (*Decision*, pp. 7 and 22) |
| `m12_exhibit_k_weekly.csv` | 12, 13 | The twelve Reserve Banks' combined balance sheet for each week from 20 November to 31 December 1914, thousands of dollars, as printed (*First Annual Report*, Exhibit K, System total, pp. 196–197); the reserve deposits of 4 December are the printed misprint |
| `m12_dec4_reserve_deposits.csv` | 12 | Each Reserve Bank's net reserve deposits on 4 December 1914 (Exhibit K, p. 197), which add to 251,067 |
| `m12_1914_other.csv` | 12, 13 | Reserve ratios before and after 16 November 1914, emergency currency, state members, and the investments of 31 December at New York and Chicago (*First Annual Report*, pp. 11, 15–16, 20 and 196) |
| `m12_h41_2026.csv` | 12, 13 | The Reserve Banks' consolidated statement of condition, Wednesday 16 December 2026 (H.4.1 of 17 December 2026, table 5), millions of dollars |
| `m13_policy_2026.csv` | 13 | Policy rates effective 10 December 2026 (implementation note of 9 December 2026), the FOMC vote, and the 2 per cent inflation goal |

The tests check that the files reproduce the figures their sources print
(for example, the Comptroller's own 26.18 and 25.46 per cent). Licence:
CC BY 4.0. Records of 1907 and United States government works are in the
public domain.
