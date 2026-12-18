# Module 5: two theories of regulation, put to the records.
# Base R only. Run:  Rscript code/r/regulation.R
# Prints key=value lines that must match code/python/regulation.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

# Part 1: concentrated gains, spread-out costs (made up).
BANKS <- 100; GAIN_PER_BANK <- 10000; HOUSEHOLDS <- 20000000
CODES <- c("capture", "mixed", "public")
features <- load_rows(root, "m05_governance.csv")
accounts <- load_rows(root, "m05_accounts.csv")
MEETING_YEAR <- 1910; MEETING_MONTH <- 11
PARTY <- c(ny = 3, treasury = 1, senate = 1, secretary = 1)

tally <- function(document, recode = character(0)) {
  rows <- features[features$document == document, ]
  codes <- ifelse(rows$key %in% names(recode), recode[rows$key], rows$code)
  sapply(CODES, function(cd) sum(codes == cd))
}

total_gain <- BANKS * GAIN_PER_BANK
whole <- function(x) formatC(round(x), format = "f", digits = 0, big.mark = ",")
out <- c(
  "m5.total_gain" = paste0("$", whole(total_gain)),
  "m5.cost_per_household_cents" = sprintf("%.0f", total_gain / HOUSEHOLDS * 100),
  "m5.stakes_ratio" = whole(GAIN_PER_BANK / (total_gain / HOUSEHOLDS)),
  "m5.party_total" = sprintf("%.0f", sum(PARTY)),
  "m5.party_ny_pct" = sprintf("%.0f", PARTY[["ny"]] / sum(PARTY) * 100),
  "m5.plan_elected_pct" = sprintf("%.0f", 5 / 5 * 100),
  "m5.law_elected_pct" = sprintf("%.1f", 6 / 9 * 100),
  "m5.law_represent_banks_pct" = sprintf("%.1f", 3 / 9 * 100)
)
for (doc in c("plan", "law")) {
  t <- tally(doc)
  for (cd in CODES) out[paste0("m5.", doc, "_", cd)] <- sprintf("%d", t[[cd]])
}
t <- tally("law", c(law_directors = "capture"))
for (cd in CODES) out[paste0("m5.law_recoded_", cd)] <- sprintf("%d", t[[cd]])
for (i in seq_len(nrow(accounts))) {
  a <- accounts[i, ]
  year <- as.integer(a$year)
  if (nchar(a$month) > 0) {
    gap <- paste((year - MEETING_YEAR) * 12 + as.integer(a$month) - MEETING_MONTH, "months")
  } else {
    gap <- paste(year - MEETING_YEAR, "years")
  }
  out[paste0("m5.gap_", a$key)] <- gap
}
print_numbers(out)
