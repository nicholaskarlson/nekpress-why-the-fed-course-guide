# Module 13: monetary policy, then and now.
# Base R only. Run:  Rscript code/r/policy_tools.R
# Prints key=value lines that must match code/python/policy_tools.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

weeks <- load_rows(root, "m12_exhibit_k_weekly.csv")
other <- load_data(root, "m12_1914_other.csv")
h41 <- load_data(root, "m12_h41_2026.csv")
policy <- load_data(root, "m13_policy_2026.csv")

PERIOD <- 8
STRENGTH <- 0.5
WORKED_LAG <- 2L
LAGS <- 0:4
QUARTERS <- 400

# Size of the swings with policy, when they are 1 without it.
amplitude <- function(lag, k = STRENGTH, period = PERIOD) {
  w <- 2 * pi / period
  sqrt(1 + k * k - 2 * k * cos(w * lag))
}

# Run the model quarter by quarter over whole cycles: the ratio of standard deviations
# (with policy / without) and the correlation between the cycle and the policy's effect.
simulate <- function(lag, k = STRENGTH, period = PERIOD, quarters = QUARTERS) {
  w <- 2 * pi / period
  t <- 0:(quarters - 1)
  cycle <- sin(w * t)
  effect <- -k * sin(w * (t - lag))
  output <- cycle + effect
  sd_pop <- function(x) sqrt(mean((x - mean(x))^2))
  cov_pop <- mean((cycle - mean(cycle)) * (effect - mean(effect)))
  c(sd_pop(output) / sd_pop(cycle), cov_pop / (sd_pop(cycle) * sd_pop(effect)))
}

# The lag at which policy neither helps nor harms: cos(w L) = k / 2.
threshold_lag <- function(k = STRENGTH, period = PERIOD) acos(k / 2) * period / (2 * pi)

out <- c()
last <- nrow(weeks)
bills <- as.integer(weeks$bills_discounted[last])
invest <- as.integer(weeks$investments[last])
out["m13.bills_1914"] <- formatC(bills, format = "d", big.mark = ",")
out["m13.investments_1914"] <- sprintf("%d", invest)
parts_ok <- other[["investments_new_york"]] + other[["investments_chicago"]] == invest
out["m13.investments_parts_ok"] <- if (parts_ok) "yes" else "no"
out["m13.own_share_1914"] <- sprintf("%.1f", invest / (bills + invest) * 100)
bought <- h41[["securities_outright"]] + h41[["repo"]]
out["m13.own_share_2026"] <- sprintf("%.2f", bought / (bought + h41[["loans"]]) * 100)
out["m13.loans_per_100_2026"] <- sprintf("%.2f", h41[["loans"]] / (bought + h41[["loans"]]) * 100)
out["m13.loans_2026_b"] <- sprintf("%.1f", h41[["loans"]] / 1000)
out["m13.securities_2026_t"] <- sprintf("%.2f", h41[["securities_outright"]] / 1000000)
out["m13.target_low"] <- sprintf("%.2f", policy[["target_low"]])
out["m13.target_high"] <- sprintf("%.2f", policy[["target_high"]])
out["m13.iorb"] <- sprintf("%.2f", policy[["iorb"]])
out["m13.primary_credit"] <- sprintf("%.2f", policy[["primary_credit"]])
out["m13.rrp_rate"] <- sprintf("%.2f", policy[["rrp_rate"]])
out["m13.srp_rate"] <- sprintf("%.2f", policy[["srp_rate"]])
inside <- policy[["target_low"]] < policy[["iorb"]] && policy[["iorb"]] < policy[["target_high"]]
out["m13.iorb_inside"] <- if (inside) "yes" else "no"
out["m13.inflation_goal"] <- sprintf("%.0f", policy[["inflation_goal"]])
out["m13.period"] <- sprintf("%d", PERIOD)
out["m13.cycles"] <- sprintf("%d", QUARTERS %/% PERIOD)
out["m13.strength"] <- sprintf("%.1f", STRENGTH)
w <- 2 * pi / PERIOD
out["m13.worked_lag"] <- sprintf("%d", WORKED_LAG)
peak <- 0
for (t in 0:(PERIOD - 1)) {
  cyc <- sin(w * t)
  eff <- -STRENGTH * sin(w * (t - WORKED_LAG))
  out[paste0("m13.q", t, "_cycle")] <- sprintf("%.2f", round(cyc, 10) + 0)
  out[paste0("m13.q", t, "_effect")] <- sprintf("%.2f", round(eff, 10) + 0)
  out[paste0("m13.q", t, "_output")] <- sprintf("%.2f", round(cyc + eff, 10) + 0)
  peak <- max(peak, abs(cyc + eff))
}
out["m13.q_peak_output"] <- sprintf("%.2f", peak)
for (lag in LAGS) {
  out[paste0("m13.amp_lag", lag)] <- sprintf("%.2f", amplitude(lag))
  s <- simulate(lag)
  out[paste0("m13.sim_lag", lag)] <- sprintf("%.2f", s[1])
  out[paste0("m13.rho_lag", lag)] <- sprintf("%.2f", round(s[2], 10) + 0)  # + 0 turns -0 into 0
}
out["m13.threshold_lag"] <- sprintf("%.2f", threshold_lag())
out["m13.threshold_rho"] <- sprintf("%.2f", -STRENGTH / 2)
out["m13.threshold_share"] <- sprintf("%.0f", threshold_lag() / PERIOD * 100)
out["m13.threshold_lag_gentle"] <- sprintf("%.2f", threshold_lag(STRENGTH / 2))
out["m13.amp_lag4_gentle"] <- sprintf("%.2f", amplitude(4, STRENGTH / 2))
out["m13.amp_lag0_gentle"] <- sprintf("%.2f", amplitude(0, STRENGTH / 2))
print_numbers(out)
