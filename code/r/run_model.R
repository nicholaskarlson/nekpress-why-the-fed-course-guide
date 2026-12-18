# Module 0: a bank run in numbers (a simple version of Diamond and Dybvig, 1983).
# Base R only. Run:  Rscript code/r/run_model.R
# Prints key=value lines that must match code/python/run_model.py.

N <- 100; PI <- 0.25; R1 <- 1.10; R <- 1.50; L <- 0.60

setup <- function() {
  cash <- N * PI * R1
  list(cash = cash, invested = N - cash)
}

patient_payout <- function(f) {
  s <- setup()
  owed_now <- N * f * R1
  if (owed_now <= s$cash) {
    left_cash <- s$cash - owed_now
    remaining <- s$invested
  } else {
    cut <- (owed_now - s$cash) / L
    if (cut > s$invested) return(0)
    left_cash <- 0
    remaining <- s$invested - cut
  }
  waiting <- N * (1 - f)
  if (waiting > 0) (remaining * R + left_cash) / waiting else 0
}

run_threshold <- function() {
  lo <- PI; hi <- 0.999999
  for (i in 1:200) {
    mid <- (lo + hi) / 2
    if (patient_payout(mid) > R1) lo <- mid else hi <- mid
  }
  (lo + hi) / 2
}

s <- setup()
available <- s$cash + s$invested * L
paid <- floor(available / R1)
out <- c(
  "m0.n" = sprintf("%d", N),
  "m0.pi_pct" = sprintf("%.0f", PI * 100),
  "m0.r1" = sprintf("%.2f", R1),
  "m0.R" = sprintf("%.2f", R),
  "m0.L" = sprintf("%.2f", L),
  "m0.cash" = sprintf("%.2f", s$cash),
  "m0.invested" = sprintf("%.2f", s$invested),
  "m0.good_patient" = sprintf("%.2f", patient_payout(PI)),
  "m0.fstar_pct" = sprintf("%.1f", run_threshold() * 100),
  "m0.run_available" = sprintf("%.2f", available),
  "m0.run_paid" = sprintf("%d", as.integer(paid)),
  "m0.run_partial" = sprintf("%.2f", available - paid * R1),
  "m0.run_nothing" = sprintf("%d", as.integer(N - paid - 1))
)
cat(paste0(names(out), "=", out), sep = "\n")
