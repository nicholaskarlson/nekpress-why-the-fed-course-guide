# Module 11: networks and correspondent ties.
# Base R only. Run:  Rscript code/r/networks.R
# Prints key=value lines that must match code/python/networks.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

poll <- load_rows(root, "m11_poll_district9.csv")
ladder <- load_rows(root, "m11_ladder.csv")
accounts <- load_data(root, "m11_accounts_1914.csv")
other <- load_data(root, "m11_other.csv")
banks <- load_rows(root, "m08_reserve_banks.csv")

STATES <- c("montana", "north_dakota", "south_dakota", "minnesota", "wisconsin_n", "michigan_n")
TWIN <- c("minneapolis", "st_paul", "twin_cities")
EARLY_VALUE <- 100L  # in hundredths, so a tie is exactly a tie; a tie goes to the older hub
LATE_VALUE <- 120L
EARLY_LEAD <- 3
NEW_BANKS <- 100
BETAS <- c(0L, 5L, 10L)

arrivals <- function(beta) {
  early <- EARLY_LEAD
  late <- 0
  for (i in seq_len(NEW_BANKS)) {
    if (EARLY_VALUE + beta * early >= LATE_VALUE + beta * late) early <- early + 1 else late <- late + 1
  }
  c(early, late)
}

# The smallest head start with which the first new bank joins the early hub.
lead_needed <- function(beta, strict = FALSE) {
  n <- 0L
  while (EARLY_VALUE + beta * n < LATE_VALUE || (strict && EARLY_VALUE + beta * n == LATE_VALUE)) n <- n + 1L
  n
}

# Rank 1 for the largest; the values here have no ties.
ranks <- function(values) {
  r <- integer(length(values))
  r[order(-values)] <- seq_along(values)
  r
}
spearman <- function(x, y) {
  n <- length(x)
  1 - 6 * sum((ranks(x) - ranks(y))^2) / (n * (n * n - 1))
}

cell <- function(city, state) as.integer(poll[poll$key == city, state])
lad <- function(key, col) as.integer(ladder[ladder$key == key, col])

out <- c()
for (beta in BETAS) {
  a <- arrivals(beta)
  tag <- sprintf("%d", beta)
  out[paste0("m11.b", tag, "_early")] <- sprintf("%d", a[1])
  out[paste0("m11.b", tag, "_late")] <- sprintf("%d", a[2])
}
out["m11.lock_in_beta"] <- sprintf("%.3f", (LATE_VALUE - EARLY_VALUE) / EARLY_LEAD / 100)
out["m11.early_value"] <- sprintf("%.1f", EARLY_VALUE / 100)
out["m11.late_value"] <- sprintf("%.1f", LATE_VALUE / 100)
out["m11.beta_b5"] <- sprintf("%.2f", BETAS[2] / 100)
out["m11.beta_b10"] <- sprintf("%.2f", BETAS[3] / 100)
out["m11.lead_needed_b5"] <- sprintf("%d", lead_needed(BETAS[2]))
out["m11.lead_strict_b5"] <- sprintf("%d", lead_needed(BETAS[2], strict = TRUE))
out["m11.new_banks"] <- sprintf("%d", NEW_BANKS)
out["m11.early_lead"] <- sprintf("%d", EARLY_LEAD)

total <- sum(sapply(STATES, function(s) cell("total", s)))
mpls <- sum(sapply(STATES, function(s) cell("minneapolis", s)))
twin <- sum(sapply(TWIN, function(city) sum(sapply(STATES, function(s) cell(city, s)))))
chicago <- sum(sapply(STATES, function(s) cell("chicago", s)))
out["m11.d9_total"] <- sprintf("%d", total)
out["m11.d9_minneapolis"] <- sprintf("%d", mpls)
out["m11.d9_twin"] <- sprintf("%d", twin)
out["m11.d9_chicago"] <- sprintf("%d", chicago)
out["m11.d9_minneapolis_pct"] <- sprintf("%.1f", mpls / total * 100)
out["m11.d9_twin_pct"] <- sprintf("%.1f", twin / total * 100)
out["m11.d9_chicago_pct"] <- sprintf("%.1f", chicago / total * 100)
for (city in c("st_paul", "twin_cities")) {
  n <- sum(sapply(STATES, function(s) cell(city, s)))
  out[paste0("m11.d9_", city, "_pct")] <- sprintf("%.1f", n / total * 100)
}
out["m11.d9_scattered"] <- sprintf("%d", sum(sapply(STATES, function(s) cell("others", s))))
mt <- sum(sapply(TWIN, function(city) cell(city, "montana")))
out["m11.mt_twin"] <- sprintf("%d", mt)
out["m11.mt_twin_pct"] <- sprintf("%.1f", mt / cell("total", "montana") * 100)
sd_total <- cell("total", "south_dakota")
out["m11.sd_total"] <- sprintf("%d", sd_total)
out["m11.sd_minneapolis"] <- sprintf("%d", cell("minneapolis", "south_dakota"))
out["m11.sd_twin"] <- sprintf("%d", sum(sapply(TWIN, function(city) cell(city, "south_dakota"))))
out["m11.sd_chicago"] <- sprintf("%d", cell("chicago", "south_dakota"))
out["m11.sd_all_but"] <- sprintf("%.0f", sd_total - other[["sd_all_but"]])
for (st in c("mn", "nd")) {
  all_key <- paste0(st, "_all")
  out[paste0("m11.", st, "_first_mpls_pct")] <- sprintf("%.1f", lad(paste0(st, "_minneapolis"), "first") / lad(all_key, "first") * 100)
  out[paste0("m11.", st, "_second_stp_pct")] <- sprintf("%.1f", lad(paste0(st, "_st_paul"), "second") / lad(all_key, "second") * 100)
  out[paste0("m11.", st, "_third_chi_pct")] <- sprintf("%.1f", lad(paste0(st, "_chicago"), "third") / lad(all_key, "third") * 100)
}

acc_keys <- c("minnesota", "north_dakota", "south_dakota", "montana", "wisconsin")
poll_keys <- c("minnesota", "north_dakota", "south_dakota", "montana", "wisconsin_n")
acc <- c(unname(accounts[acc_keys]), accounts[["iowa"]])
votes <- c(sapply(poll_keys, function(p) sum(sapply(TWIN, function(city) cell(city, p)))),
           other[["iowa_minneapolis"]] + other[["iowa_twin_cities"]])
ballots <- c(sapply(poll_keys, function(p) cell("total", p)), other[["iowa_total"]])
votes <- unname(as.numeric(votes))
ballots <- unname(as.numeric(ballots))
tags <- c(acc_keys, "iowa")
for (i in seq_along(tags)) {
  out[paste0("m11.t_", tags[i], "_accounts")] <- formatC(acc[i], format = "f", digits = 0, big.mark = ",")
  out[paste0("m11.t_", tags[i], "_votes")] <- sprintf("%.0f", votes[i])
  out[paste0("m11.t_", tags[i], "_ballots")] <- sprintf("%.0f", ballots[i])
  out[paste0("m11.t_", tags[i], "_share")] <- sprintf("%.1f", votes[i] / ballots[i] * 100)
}
out["m11.rho_counts"] <- sprintf("%.2f", spearman(acc, votes))
out["m11.rho_shares"] <- sprintf("%.2f", spearman(acc, votes / ballots))
d9 <- seq_len(length(acc) - 1)
out["m11.rho_counts_d9"] <- sprintf("%.2f", spearman(acc[d9], votes[d9]))
out["m11.rho_shares_d9"] <- sprintf("%.2f", spearman(acc[d9], (votes / ballots)[d9]))
out["m11.accounts_total"] <- formatC(sum(accounts), format = "f", digits = 0, big.mark = ",")
for (k in c("washington", "other")) {
  out[paste0("m11.t_", k, "_accounts")] <- formatC(accounts[[k]], format = "f", digits = 0, big.mark = ",")
}
out["m11.accounts_mn_pct"] <- sprintf("%.1f", accounts[["minnesota"]] / sum(accounts) * 100)
out["m11.iowa_chicago_pct"] <- sprintf("%.1f", other[["iowa_chicago"]] / other[["iowa_total"]] * 100)
out["m11.iowa_twin"] <- sprintf("%.0f", other[["iowa_minneapolis"]] + other[["iowa_twin_cities"]])
out["m11.rounds_ratio"] <- sprintf("%.1f", other[["rounds_chicago"]] / other[["rounds_twin_cities"]])
for (pair in list(c("resources_1914", "1914"), c("assets_2026", "2026"))) {
  v <- as.numeric(banks[[pair[1]]])
  m <- v[banks$key == "minneapolis"]
  out[paste0("m11.mpls_share_", pair[2])] <- sprintf("%.1f", m / sum(v) * 100)
  out[paste0("m11.mpls_rank_", pair[2])] <- sprintf("%d", 1L + sum(v > m))
}
print_numbers(out)
