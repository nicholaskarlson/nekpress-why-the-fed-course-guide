# Module 7: who should supply the money?
# Base R only. Run:  Rscript code/r/note_issue.R
# Prints key=value lines that must match code/python/note_issue.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

COLLATERAL_SHARE <- 1.00; GOLD_SHARE <- 0.40; NOTES <- 1000000
GOODS <- 100; ADJUST <- 0.5; PERIODS <- 10
SHOCKS <- c("1" = 0.10, "6" = 0.10)

votes <- load_rows(root, "m07_votes_1913.csv")
rownames(votes) <- votes$key
h41 <- load_data(root, "m07_h41_2026.csv")

price_path <- function(rule, adjust = ADJUST) {
  prices <- numeric(PERIODS + 1)
  prices[1] <- 1.0                       # period 0
  fixed_notes <- GOODS * prices[1]
  for (t in 1:PERIODS) {
    p <- prices[t]
    notes <- if (rule == "real_bills") GOODS * p else fixed_notes
    nxt <- p + adjust * (notes / GOODS - p)
    shock <- if (as.character(t) %in% names(SHOCKS)) SHOCKS[[as.character(t)]] else 0
    prices[t + 1] <- nxt * (1 + shock)
  }
  prices                                 # prices[t + 1] is period t
}

out <- c(
  "m7.notes" = money(NOTES),
  "m7.collateral" = money(NOTES * COLLATERAL_SHARE),
  "m7.gold" = money(NOTES * GOLD_SHARE),
  "m7.notes_per_gold" = sprintf("%.2f", 1 / GOLD_SHARE)
)
for (rule in c("real_bills", "fixed")) {
  tag <- if (rule == "real_bills") "rb" else "fx"
  p <- price_path(rule)
  for (t in c(1, 2, 5, 6, 10)) out[paste0("m7.", tag, "_p", t)] <- sprintf("%.3f", p[t + 1])
}
out["m7.fx_slow_p10"] <- sprintf("%.3f", price_path("fixed", 0.25)[11])
out["m7.rb_slow_p10"] <- sprintf("%.3f", price_path("real_bills", 0.25)[11])
for (k in votes$key) {
  yeas <- as.integer(votes[k, "yeas"]); nays <- as.integer(votes[k, "nays"])
  out[paste0("m7.vote_", k, "_pct")] <- sprintf("%.1f", yeas / (yeas + nays) * 100)
}
members <- as.integer(votes["house_final", "yeas"]) + as.integer(votes["house_final", "nays"]) +
  as.integer(votes["house_final", "not_voting"])
out["m7.house_final_members"] <- sprintf("%d", members)
out["m7.house_final_of_all_pct"] <- sprintf("%.1f", as.integer(votes["house_final", "yeas"]) / members * 100)
out["m7.h41_notes_tn"] <- sprintf("%.2f", h41[["notes_outstanding"]] / 1e6)
out["m7.h41_collateral_tn"] <- sprintf("%.2f", h41[["collateral"]] / 1e6)
out["m7.h41_gold_bn"] <- sprintf("%.1f", h41[["gold_certificates"]] / 1e3)
out["m7.h41_gold_pct"] <- sprintf("%.2f", h41[["gold_certificates"]] / h41[["collateral"]] * 100)
out["m7.h41_securities_pct"] <- sprintf("%.1f", h41[["securities"]] / h41[["collateral"]] * 100)
parts <- h41[["gold_certificates"]] + h41[["sdr_certificates"]] + h41[["securities"]] + h41[["other_assets"]]
out["m7.h41_parts_gap"] <- sprintf("%.0f", abs(parts - h41[["collateral"]]))
print_numbers(out)
