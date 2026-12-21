# Module 0: a bank run in numbers (a simple version of Diamond and Dybvig, 1983).
# Base R only. Run:  Rscript code/r/run_model.R
# Prints key=value lines that must match code/python/run_model.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

N <- 100; PI <- 0.25; R1 <- 1.10; R <- 1.50; L <- 0.60

setup <- function() {
  cash <- N * PI * R1
  list(cash = cash, invested = N - cash)
}

patient_payout <- function(f, R_ = R, L_ = L) {
  s <- setup()
  owed_now <- N * f * R1
  if (owed_now <= s$cash) {
    left_cash <- s$cash - owed_now
    remaining <- s$invested
  } else {
    cut <- (owed_now - s$cash) / L_
    if (cut > s$invested) return(0)
    left_cash <- 0
    remaining <- s$invested - cut
  }
  waiting <- N * (1 - f)
  if (waiting > 0) (remaining * R_ + left_cash) / waiting else 0
}

run_threshold <- function(R_ = R, L_ = L) {
  lo <- PI; hi <- 0.999999
  for (i in 1:200) {
    mid <- (lo + hi) / 2
    if (patient_payout(mid, R_, L_) > R1) lo <- mid else hi <- mid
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
  "m0.project_return" = sprintf("%.2f", s$invested * R),
  "m0.n_patient" = sprintf("%.0f", N * (1 - PI)),
  "m0.fstar_pct" = sprintf("%.1f", run_threshold() * 100),
  "m0.run_available" = sprintf("%.2f", available),
  "m0.run_paid" = sprintf("%d", as.integer(paid)),
  "m0.run_partial" = sprintf("%.2f", available - paid * R1),
  "m0.run_nothing" = sprintf("%d", as.integer(N - paid - 1))
)
# How the run threshold moves with the assumptions (Work the numbers).
for (liq in c(0.5, 0.6, 0.7, 0.8, 0.9)) {
  out[paste0("m0.fstar_L", round(liq * 100))] <- sprintf("%.1f", run_threshold(L_ = liq) * 100)
}
for (f in c(0.40, 0.45)) {
  tag <- sprintf("%d", round(f * 100))
  paid_f <- N * f * R1
  cut_f <- (paid_f - s$cash) / L
  out[paste0("m0.case", tag, "_paid")] <- sprintf("%.2f", paid_f)
  out[paste0("m0.case", tag, "_cut")] <- sprintf("%.2f", cut_f)
  out[paste0("m0.case", tag, "_left")] <- sprintf("%.2f", s$invested - cut_f)
  out[paste0("m0.case", tag, "_waiter")] <- sprintf("%.3f", patient_payout(f))
}
out["m0.fstar_R130"] <- sprintf("%.1f", run_threshold(R_ = 1.30) * 100)
out["m0.good_patient_R130"] <- sprintf("%.2f", patient_payout(PI, R_ = 1.30))
print_numbers(out)
