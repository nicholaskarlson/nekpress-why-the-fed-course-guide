# Module 6: ownership and control of a Federal Reserve Bank.
# Base R only. Run:  Rscript code/r/ownership.R
# Prints key=value lines that must match code/python/ownership.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

rules <- load_rows(root, "m06_earnings_rules.csv")
rownames(rules) <- rules$key
pct_of <- function(v, col) as.numeric(rules[v, col]) / 100

CAPITAL <- 100000000; RATE <- 0.09
PAID_IN <- 3000
MEMBER_LOANS <- 10000000; RATE_CUT <- 0.01
PARTS <- c("dividend", "surplus", "us", "banks", "depositors")

split_earnings <- function(v, earnings, capital = CAPITAL, surplus_full = FALSE) {
  dividend <- min(earnings, capital * pct_of(v, "dividend_pct"))
  rest <- earnings - dividend
  to_surplus <- if (surplus_full) 0 else rest * pct_of(v, "surplus_share_pct")
  remainder <- rest - to_surplus
  c(dividend = dividend, surplus = to_surplus,
    us = remainder * pct_of(v, "excess_us_pct"),
    banks = remainder * pct_of(v, "excess_banks_pct"),
    depositors = remainder * pct_of(v, "excess_depositors_pct"))
}

out <- c("m6.capital" = money(CAPITAL), "m6.earnings" = money(CAPITAL * RATE))
for (v in rules$key) {
  s <- split_earnings(v, CAPITAL * RATE)
  for (p in PARTS) out[paste0("m6.", v, "_", p)] <- money(s[[p]])
  s <- split_earnings(v, CAPITAL * RATE, surplus_full = TRUE)
  for (p in PARTS) out[paste0("m6.", v, "_full_", p)] <- money(s[[p]])
  out[paste0("m6.", v, "_small_dividend")] <- money(PAID_IN * pct_of(v, "dividend_pct"))
}
for (v in c("house", "law")) {
  base <- split_earnings(v, CAPITAL * RATE)
  s <- split_earnings(v, CAPITAL * 0.12)
  for (p in PARTS) {
    out[paste0("m6.try12_", v, "_", p)] <- money(s[[p]])
    out[paste0("m6.try12_", v, "_", p, "_more")] <- money(s[[p]] - base[[p]])
  }
}
saving <- MEMBER_LOANS * RATE_CUT
out["m6.rate_cut_saving"] <- money(saving)
out["m6.rate_cut_law_us_loss"] <- money(saving * pct_of("law", "excess_us_pct"))
out["m6.rate_cut_house_us_loss"] <- money(saving * pct_of("house", "excess_us_pct"))
out["m6.rate_cut_house_banks_net"] <- money(saving - saving * pct_of("house", "excess_banks_pct"))
print_numbers(out)
