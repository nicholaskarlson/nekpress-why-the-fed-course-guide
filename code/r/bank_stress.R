# Module 1: liquidity and solvency for the made-up country bank of 1907.
# Base R only. Run:  Rscript code/r/bank_stress.R
# Prints key=value lines that must match code/python/bank_stress.py.

DEPOSITS <- 100000; VAULT <- 10000; PORTLAND <- 15000; LOANS <- 95000
EQUITY <- VAULT + PORTLAND + LOANS - DEPOSITS
DISCOUNTS <- c(0.10, 0.20, 0.30, 0.40, 0.50)
KNICK_CASH <- 8e6; KNICK_MINUTES <- 180; KNICK_DEPOSITS <- 62e6
SVB_OUTFLOW_BN <- 40; SVB_SHARE_PCT <- 85

money <- function(x) paste0("$", formatC(round(x), format = "f", digits = 0, big.mark = ","))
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
}
sold <- 10000 / (1 - 0.20)
out["m1.sold_20"] <- money(sold)
out["m1.loss_20"] <- money(sold - 10000)
out["m1.equity_after_20"] <- money(EQUITY - (sold - 10000))
out["m1.knick_per_minute"] <- money(KNICK_CASH / KNICK_MINUTES)
out["m1.knick_share_pct"] <- sprintf("%.1f", KNICK_CASH / KNICK_DEPOSITS * 100)
out["m1.svb_outflow_bn"] <- sprintf("%d", as.integer(SVB_OUTFLOW_BN))
out["m1.svb_share_pct"] <- sprintf("%d", as.integer(SVB_SHARE_PCT))
cat(paste0(names(out), "=", out), sep = "\n")
