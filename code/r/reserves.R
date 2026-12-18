# Module 2: reserves, the reserve pyramid and the Comptroller's count of 1907.
# Base R only. Run:  Rscript code/r/reserves.R
# Prints key=value lines that must match code/python/reserves.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

# Part 1: the made-up bank (book, Chapter 2 box).
DEPOSITS <- 100000; VAULT <- 10000; BALANCE <- 15000
# The 1907 rules (Comptroller's report, 1907, p. 15).
COUNTRY_RATE <- 0.15; COUNTRY_VAULT_SHARE <- 0.40
RC_RATE <- 0.25; RC_NY_SHARE <- 0.50; CENTRAL_RATE <- 0.25

d <- load_data(root, "m02_reserves_1907.csv")

required <- COUNTRY_RATE * DEPOSITS
# Part 2: cash, anywhere in the pyramid, behind one dollar of the country bank's balance.
per_dollar <- RC_RATE * (1 - RC_NY_SHARE) + RC_RATE * RC_NY_SHARE * CENTRAL_RATE
behind_balance <- BALANCE * per_dollar
cash_total <- VAULT + behind_balance

# Part 3: the Comptroller's dollar figures for 22 August 1907.
parts <- d[["rc_with_central"]] + d[["rc_redemption"]] + d[["rc_cash"]]
central_excess <- d[["central_held"]] - CENTRAL_RATE * d[["central_liab"]]
rc_excess <- d[["rc_held"]] - RC_RATE * d[["rc_liab"]]

out <- c(
  "m2.required" = money(required),
  "m2.required_vault" = money(COUNTRY_VAULT_SHARE * required),
  "m2.held" = money(VAULT + BALANCE),
  "m2.excess" = money(VAULT + BALANCE - required),
  "m2.rc_reserve" = money(BALANCE * RC_RATE),
  "m2.rc_cash" = money(BALANCE * RC_RATE * (1 - RC_NY_SHARE)),
  "m2.ny_deposit" = money(BALANCE * RC_RATE * RC_NY_SHARE),
  "m2.ny_cash" = money(BALANCE * RC_RATE * RC_NY_SHARE * CENTRAL_RATE),
  "m2.behind_balance" = money(behind_balance),
  "m2.cash_total" = money(cash_total),
  "m2.behind_balance_h100" = money(BALANCE * (RC_RATE * (1 - 1) + RC_RATE * 1 * CENTRAL_RATE)),
  "m2.cash_share_pct" = pct(cash_total / (VAULT + BALANCE)),
  "m2.per_thousand" = paste0("$", formatC(per_dollar * 1000, format = "f", digits = 2, big.mark = ",")),
  "m2.legal_minimum_pct" = pct(COUNTRY_VAULT_SHARE + (1 - COUNTRY_VAULT_SHARE) * per_dollar),
  "m2.central_ratio_pct" = pct(d[["central_held"]] / d[["central_liab"]], 2),
  "m2.rc_ratio_pct" = pct(d[["rc_held"]] / d[["rc_liab"]], 2),
  "m2.report_central_pct" = sprintf("%.2f", d[["report_central_pct"]]),
  "m2.report_rc_pct" = sprintf("%.2f", d[["report_rc_pct"]]),
  "m2.rc_elsewhere_pct" = pct(d[["rc_with_central"]] / d[["rc_held"]]),
  "m2.rc_cash_share_pct" = pct(d[["rc_cash"]] / d[["rc_held"]]),
  "m2.parts_gap" = money(abs(parts - d[["rc_held"]])),
  "m2.country_required_pct" = pct(d[["country_required"]] / d[["country_liab"]], 2),
  "m2.central_excess" = millions(central_excess),
  "m2.rc_excess" = millions(rc_excess),
  "m2.excess_total" = millions(central_excess + rc_excess),
  "m2.treasury" = money(d[["treasury_deposits"]]),
  "m2.treasury_vs_rc_pct" = pct(d[["treasury_deposits"]] / d[["rc_held"]]),
  "m2.treasury_vs_excess" = sprintf("%.2f", d[["treasury_deposits"]] / (central_excess + rc_excess))
)
print_numbers(out)
