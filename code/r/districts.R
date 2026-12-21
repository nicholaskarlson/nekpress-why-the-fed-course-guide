# Module 8: central and regional decisions.
# Base R only. Run:  Rscript code/r/districts.R
# Prints key=value lines that must match code/python/districts.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

rates <- load_rows(root, "m08_discount_rates_1914.csv")
banks <- load_rows(root, "m08_reserve_banks.csv")
totals <- load_data(root, "m08_totals.csv")

CENTER <- 6.0
LAMBDAS <- c(0, 1, 3)

# The rate that minimizes (r - proposed)^2 + lam * (r - center)^2.
pull <- function(proposed, lam, center = CENTER) center + (proposed - center) / (1 + lam)

concentration <- function(values) {
  total <- sum(values)
  shares <- values / total
  hhi <- sum(shares^2)
  c(total = total, top = max(shares), hhi = hhi, eff = 1 / hhi)
}

out <- c()
for (lam in LAMBDAS) {
  tag <- sprintf("%.0f", lam)
  out[paste0("m8.pull", tag, "_weight")] <- sprintf("%.2f", 1 / (1 + lam))
  out[paste0("m8.pull", tag, "_low")] <- sprintf("%.2f", pull(totals[["proposed_low"]], lam))
  out[paste0("m8.pull", tag, "_high")] <- sprintf("%.2f", pull(totals[["proposed_high"]], lam))
}
for (when in c("nov16", "jan1")) {
  v <- as.numeric(rates[[paste0("r90_", when)]])
  m <- mean(v)
  out[paste0("m8.r90_", when, "_mean")] <- sprintf("%.2f", m)
  out[paste0("m8.r90_", when, "_sd")] <- sprintf("%.2f", sqrt(mean((v - m)^2)))
  out[paste0("m8.r90_", when, "_low")] <- sprintf("%.1f", min(v))
  out[paste0("m8.r90_", when, "_high")] <- sprintf("%.1f", max(v))
  out[paste0("m8.r90_", when, "_range")] <- sprintf("%.1f", max(v) - min(v))
}
changes <- as.integer(rates$r90_changes)
out["m8.r90_banks_changed"] <- sprintf("%d", sum(changes > 0))
out["m8.r90_changes"] <- sprintf("%d", sum(changes))
out["m8.r90_fell"] <- sprintf("%d", sum(as.numeric(rates$r90_jan1) < as.numeric(rates$r90_nov16)))
for (name in c("resources_1914", "capital_1914", "assets_2026", "capital_2026")) {
  v <- as.numeric(banks[[name]])
  cc <- concentration(v)
  ny <- v[banks$key == "new_york"]
  out[paste0("m8.", name, "_ny_pct")] <- sprintf("%.1f", ny / cc[["total"]] * 100)
  out[paste0("m8.", name, "_hhi")] <- sprintf("%.3f", cc[["hhi"]])
  out[paste0("m8.", name, "_eff")] <- sprintf("%.1f", cc[["eff"]])
  out[paste0("m8.", name, "_gap")] <- sprintf("%.0f", abs(cc[["total"]] - totals[[name]]))
  out[paste0("m8.", name, "_ny_share")] <- sprintf("%.4f", ny / cc[["total"]])
  out[paste0("m8.", name, "_ny_sq")] <- sprintf("%.4f", (ny / cc[["total"]])^2)
}
out["m8.resources_1914_total_m"] <- sprintf("%.1f", totals[["resources_1914"]] * 1e3 / 1e6)
out["m8.assets_2026_total_tn"] <- sprintf("%.2f", totals[["assets_2026"]] / 1e6)
out["m8.equal_share_pct"] <- sprintf("%.1f", 100 / nrow(banks))
out["m8.equal_hhi"] <- sprintf("%.3f", 1 / nrow(banks))
for (i in seq_len(nrow(banks))) {
  k <- banks$key[i]
  j <- which(rates$key == k)
  out[paste0("m8.t_", k, "_r90_nov16")] <- sprintf("%g", as.numeric(rates$r90_nov16[j]))
  out[paste0("m8.t_", k, "_r90_jan1")] <- sprintf("%g", as.numeric(rates$r90_jan1[j]))
  out[paste0("m8.t_", k, "_farm_jan1")] <- sprintf("%g", as.numeric(rates$farm_jan1[j]))
  out[paste0("m8.t_", k, "_r90_changes")] <- sprintf("%d", as.integer(rates$r90_changes[j]))
  for (col in c("resources_1914", "capital_1914", "assets_2026", "capital_2026")) {
    out[paste0("m8.t_", k, "_", col)] <- formatC(as.numeric(banks[[col]][i]), format = "f", digits = 0, big.mark = ",")
  }
}
print_numbers(out)
