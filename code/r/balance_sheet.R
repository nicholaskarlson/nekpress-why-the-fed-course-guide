# Module 12: a central bank's balance sheet.
# Base R only. Run:  Rscript code/r/balance_sheet.R
# Prints key=value lines that must match code/python/balance_sheet.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

weeks <- load_rows(root, "m12_exhibit_k_weekly.csv")
dec4_banks <- load_data(root, "m12_dec4_reserve_deposits.csv")
other <- load_data(root, "m12_1914_other.csv")
h41 <- load_data(root, "m12_h41_2026.csv")

DEPOSITS <- 1000000
NATIONAL <- c(50.0, 53.0)
STATE <- c(20.0, 20.8)
RESOURCES <- c("total_cash", "bills_discounted", "investments", "other_resources")
LIABILITIES <- c("reserve_deposits", "notes", "capital")

num <- function(i, key) as.integer(weeks[[key]][i])
balances <- function(i) {
  res <- sum(sapply(RESOURCES, function(k) num(i, k)))
  liab <- sum(sapply(LIABILITIES, function(k) num(i, k)))
  res == num(i, "total_resources") && res == liab && liab == num(i, "total_liabilities")
}
mill <- function(thousands) sprintf("%.1f", thousands / 1000)
share <- function(part, whole, digits = 1) sprintf(paste0("%.", digits, "f"), part / whole * 100)
commas <- function(x) formatC(x, format = "f", digits = 0, big.mark = ",")

out <- c()
for (cls in c("central_reserve", "reserve_city", "country")) {
  old <- other[[paste0("old_", cls, "_pct")]]
  new <- other[[paste0("new_", cls, "_pct")]]
  out[paste0("m12.freed_", cls)] <- money(DEPOSITS * (old - new) / 100)
  out[paste0("m12.mult_old_", cls)] <- sprintf("%.2f", 100 / old)
  out[paste0("m12.mult_new_", cls)] <- sprintf("%.2f", 100 / new)
}
out["m12.deposits"] <- money(DEPOSITS)
freed <- DEPOSITS * (other[["old_reserve_city_pct"]] - other[["new_reserve_city_pct"]]) / 100
out["m12.max_new_deposits"] <- money(freed * 100 / other[["new_reserve_city_pct"]])
nat <- (NATIONAL[2] / NATIONAL[1] - 1) * 100
sta <- (STATE[2] / STATE[1] - 1) * 100
out["m12.did_national"] <- sprintf("%.1f", nat)
out["m12.did_state"] <- sprintf("%.1f", sta)
out["m12.did"] <- sprintf("%.1f", nat - sta)

nw <- nrow(weeks)
ok <- sapply(seq_len(nw), balances)
out["m12.weeks"] <- sprintf("%d", nw)
out["m12.weeks_balanced"] <- sprintf("%d", sum(ok))
cash_ok <- all(sapply(seq_len(nw), function(i) num(i, "gold") + num(i, "legal_tender") == num(i, "total_cash")))
out["m12.cash_parts_ok"] <- if (cash_ok) "yes" else "no"
d4 <- which(weeks$date == "1914-12-04")
column <- sum(dec4_banks)
out["m12.dec4_printed"] <- commas(num(d4, "reserve_deposits"))
out["m12.dec4_column"] <- commas(column)
out["m12.dec4_gap"] <- commas(num(d4, "reserve_deposits") - column)
out["m12.dec4_gap_m"] <- sprintf("%.0f", (num(d4, "reserve_deposits") - column) / 1000)
for (bank in names(dec4_banks)) out[paste0("m12.dec4_", bank)] <- commas(dec4_banks[[bank]])
fixed <- column + num(d4, "notes") + num(d4, "capital")
out["m12.dec4_fixed_balances"] <- if (fixed == num(d4, "total_liabilities")) "yes" else "no"
for (pair in list(c("nov20", "1"), c("dec31", as.character(nw)))) {
  i <- as.integer(pair[2])
  total <- num(i, "total_resources")
  out[paste0("m12.cash_share_", pair[1])] <- share(num(i, "total_cash"), total)
  out[paste0("m12.bills_share_", pair[1])] <- share(num(i, "bills_discounted"), total)
  out[paste0("m12.bills_", pair[1])] <- mill(num(i, "bills_discounted"))
  out[paste0("m12.notes_", pair[1])] <- mill(num(i, "notes"))
  out[paste0("m12.total_", pair[1])] <- mill(total)
}
out["m12.cash_dec31"] <- mill(num(nw, "total_cash"))
out["m12.deposits_share_dec31"] <- share(num(nw, "reserve_deposits"), num(nw, "total_liabilities"))
out["m12.notes_share_dec31"] <- share(num(nw, "notes"), num(nw, "total_liabilities"))
out["m12.capital_share_dec31"] <- share(num(nw, "capital"), num(nw, "total_liabilities"))
out["m12.bills_growth"] <- sprintf("%.2f", num(nw, "bills_discounted") / num(1, "bills_discounted"))
for (i in seq_len(nw)) {
  out[paste0("m12.w", i, "_cash")] <- mill(num(i, "total_cash"))
  out[paste0("m12.w", i, "_bills")] <- mill(num(i, "bills_discounted"))
  out[paste0("m12.w", i, "_deposits")] <- mill(num(i, "reserve_deposits"))
  out[paste0("m12.w", i, "_notes")] <- mill(num(i, "notes"))
  out[paste0("m12.w", i, "_total")] <- mill(num(i, "total_resources"))
  out[paste0("m12.w", i, "_ok")] <- if (ok[i]) "yes" else "no"
}
out["m12.emergency_ratio"] <- sprintf("%.0f", other[["emergency_currency"]] / num(nw, "notes"))
left <- other[["emergency_currency"]] - other[["emergency_withdrawn"]]
out["m12.emergency_left_ratio"] <- sprintf("%.0f", left / num(nw, "notes"))
out["m12.state_members"] <- sprintf("%.0f", other[["state_banks_joined"]] + other[["trust_companies_joined"]])

assets <- h41[["total_assets"]]
out["m12.assets_2026_t"] <- sprintf("%.2f", assets / 1000000)
out["m12.securities_share_2026"] <- share(h41[["securities_outright"]], assets)
out["m12.loans_share_2026"] <- share(h41[["loans"]], assets, 2)
out["m12.gold_share_2026"] <- share(h41[["gold_certificates"]], assets, 2)
out["m12.notes_share_2026"] <- share(h41[["notes"]], assets)
out["m12.reserves_share_2026"] <- share(h41[["reserve_balances"]], assets)
out["m12.tga_share_2026"] <- share(h41[["treasury_general_account"]], assets)
out["m12.capital_share_2026"] <- share(h41[["total_capital"]], assets, 2)
out["m12.h41_rounding"] <- sprintf("%.0f", h41[["total_liabilities"]] + h41[["total_capital"]] - assets)
print_numbers(out)
