# Module 1: liquidity and solvency for the made-up country bank of 1907.
# Base R only. Run:  Rscript code/r/bank_stress.R
# Prints key=value lines that must match code/python/bank_stress.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

DEPOSITS <- 100000; VAULT <- 10000; PORTLAND <- 15000; LOANS <- 95000
EQUITY <- VAULT + PORTLAND + LOANS - DEPOSITS
DISCOUNTS <- c(0.10, 0.20, 0.30, 0.40, 0.50)

# The Knickerbocker run (22 October 1907) and Silicon Valley Bank (9 March 2023)
# come from the data files, each row with its source.
KNICK <- load_data(root, "m01_knickerbocker.csv")
SVB <- load_data(root, "m01_svb_2023.csv")

max_payable <- function(d) VAULT + LOANS * (1 - d)
insolvency_point <- function(d) VAULT + EQUITY * (1 - d) / d

out <- c(
  "m1.deposits" = money(DEPOSITS),
  "m1.vault" = money(VAULT),
  "m1.portland" = money(PORTLAND),
  "m1.loans" = money(LOANS),
  "m1.equity" = money(EQUITY),
  "m1.first_day" = money(VAULT),
  "m1.with_portland" = money(VAULT + PORTLAND)
)
for (d in DISCOUNTS) {
  k <- sprintf("%.0f", d * 100)
  out[paste0("m1.wstar_", k)] <- money(insolvency_point(d))
  out[paste0("m1.cap_", k)] <- money(max_payable(d))
  out[paste0("m1.reach_", k)] <- if (insolvency_point(d) <= max_payable(d)) "yes" else "no"
}
sold <- 10000 / (1 - 0.20)
out["m1.sold_20"] <- money(sold)
out["m1.loss_20"] <- money(sold - 10000)
out["m1.equity_after_20"] <- money(EQUITY - (sold - 10000))

# A rate and a share from the data file (Work the numbers).
per_minute <- KNICK[["run_cash"]] / KNICK[["run_minutes"]]
share <- KNICK[["run_cash"]] / KNICK[["deposits"]]
out["m1.knick_per_minute"] <- money(per_minute)
out["m1.knick_share_pct"] <- sprintf("%.1f", share * 100)
out["m1.svb_outflow_bn"] <- sprintf("%.0f", SVB[["outflow_9mar_bn"]])
out["m1.svb_share_pct"] <- sprintf("%.0f", SVB[["share_pct"]])
# The discount at which running out of equity and running out of cash meet: d = EQUITY / LOANS.
out["m1.d_cross_pct"] <- sprintf("%.1f", EQUITY / LOANS * 100)
print_numbers(out)
