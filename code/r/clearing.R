# Module 3: clearing, loan certificates, and stocks and flows.
# Base R only. Run:  Rscript code/r/clearing.R
# Prints key=value lines that must match code/python/clearing.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

BANKS <- c("A", "B", "C", "D")
# What each made-up bank owes each other bank at the end of a day, in dollars
# (row pays column). Invented for illustration.
OWES <- matrix(c(
      0, 50000, 30000, 20000,
  40000,     0, 25000, 10000,
  35000, 30000,     0, 15000,
  20000, 15000, 30000,     0
), nrow = 4, byrow = TRUE, dimnames = list(BANKS, BANKS))

NY <- load_data(root, "m03_clearing_1907.csv")
DATES <- load_dates(root, "m03_dates_1907.csv")

gross <- sum(OWES)
net <- colSums(OWES) - rowSums(OWES)  # receives minus pays
bilateral <- 0
for (i in 1:3) for (j in (i + 1):4) bilateral <- bilateral + abs(OWES[i, j] - OWES[j, i])
multilateral <- sum(-net[net < 0])
debtor <- names(net)[which.min(net)]
debit <- -min(net)
ltv <- NY[["ltv_pct"]] / 100

days_first <- as.numeric(DATES[["final_cancellation"]] - DATES[["first_issue"]])
days_printed <- as.numeric(DATES[["final_cancellation"]] - DATES[["printed_first_issue"]])

out <- c(
  "m3.gross" = money(gross),
  "m3.bilateral" = money(bilateral),
  "m3.multilateral" = money(multilateral),
  "m3.multilateral_pct" = pct(multilateral / gross),
  "m3.debtor" = debtor,
  "m3.debit" = money(debit),
  "m3.collateral" = money(debit / ltv),
  "m3.interest_month" = money(debit * NY[["interest_pct"]] / 100 * 1 / 12),
  "m3.cushion_pct" = pct(1 - ltv, 0),
  "m3.chicago_ltv_pct" = pct(100 / NY[["chicago_cover_pct"]]),
  "m3.gross_issue" = money(NY[["gross_issue"]]),
  "m3.max_outstanding" = money(NY[["max_outstanding"]]),
  "m3.andrew_large" = money(NY[["andrew_large"]]),
  "m3.peak_share_pct" = pct(NY[["max_outstanding"]] / NY[["gross_issue"]]),
  "m3.ny_share_of_andrew_pct" = pct(NY[["gross_issue"]] / NY[["andrew_large"]]),
  "m3.largest_share_pct" = pct(NY[["largest_bank"]] / NY[["gross_issue"]]),
  "m3.banks_took_pct" = pct(NY[["banks_took"]] / NY[["banks_members"]], 0),
  "m3.avg_certificate" = money(NY[["gross_issue"]] / NY[["certificates"]]),
  "m3.cities_used_pct" = pct(NY[["andrew_cities_used"]] / NY[["andrew_cities"]]),
  "m3.days_from_first" = sprintf("%.0f", days_first),
  "m3.days_from_printed" = sprintf("%.0f", days_printed),
  "m3.weeks_from_first" = sprintf("%g", days_first / 7)
)
for (b in BANKS) {
  x <- net[[b]]
  out[paste0("m3.net_", b)] <- paste0(if (x > 0) "receives " else if (x < 0) "pays " else "", money(abs(x)))
}
print_numbers(out)
