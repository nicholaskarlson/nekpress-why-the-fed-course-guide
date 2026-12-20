# Module 9: seasonal credit and the farm.
# Base R only. Run:  Rscript code/r/farm_credit.R
# Prints key=value lines that must match code/python/farm_credit.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

rules <- load_data(root, "m09_farm_paper_1914.csv")
rates <- load_rows(root, "m08_discount_rates_1914.csv")
banks <- load_rows(root, "m08_reserve_banks.csv")
weeks <- load_rows(root, "m09_seasonal_credit.csv")

FARM_VALUE <- 10000
CROP_NOTE <- 1000
NOTE_RATE <- 0.06
MONTHS <- c("January", "February", "March", "April", "May", "June", "July", "August", "September",
            "October", "November", "December")

discount <- function(face, rate, months) face * rate * months / 12

# Average of the Wednesday levels in each year and month.
d <- as.Date(weeks$date)
value <- as.numeric(weeks$value)
year <- as.integer(format(d, "%Y"))
month <- as.integer(format(d, "%m"))
ym <- aggregate(value, by = list(year = year, month = month), FUN = mean)
names(ym)[3] <- "mean"
# For each calendar month, its average over the years, as a share of the average month.
month_avg <- sapply(1:12, function(m) mean(ym$mean[ym$month == m]))
index <- 100 * month_avg / mean(month_avg)

out <- c(
  "m9.farm_value" = money(FARM_VALUE),
  "m9.land_loan_max" = money(FARM_VALUE * rules[["land_share"]] / 100),
  "m9.land_years" = sprintf("%.0f", rules[["land_years"]]),
  "m9.house_land_months" = sprintf("%.0f", rules[["house_land_months"]]),
  "m9.land_term_ratio" = sprintf("%.0f", rules[["land_years"]] * 12 / rules[["house_land_months"]]),
  "m9.crop_note" = money(CROP_NOTE),
  "m9.note_discount6" = money(discount(CROP_NOTE, NOTE_RATE, 6)),
  "m9.note_proceeds6" = money(CROP_NOTE - discount(CROP_NOTE, NOTE_RATE, 6)),
  "m9.note_discount3" = money(discount(CROP_NOTE, NOTE_RATE, 3)),
  "m9.true_rate6" = sprintf("%.2f", NOTE_RATE / (1 - NOTE_RATE * 6 / 12) * 100),
  "m9.true_rate3" = sprintf("%.2f", NOTE_RATE / (1 - NOTE_RATE * 3 / 12) * 100)
)
share <- rules[["reg5_share"]] / 100
limits <- as.numeric(banks$capital_1914) * 1000 * share
names(limits) <- banks$key
total_limit <- sum(limits)
resources <- sum(as.numeric(banks$resources_1914) * 1000)
for (k in c("minneapolis", "kansas_city", "dallas", "atlanta", "new_york")) {
  out[paste0("m9.reg5_", k)] <- money(limits[[k]])
}
mpls <- as.numeric(banks$resources_1914[banks$key == "minneapolis"]) * 1000
out["m9.reg5_minneapolis_pct"] <- sprintf("%.1f", limits[["minneapolis"]] / mpls * 100)
out["m9.reg5_total"] <- money(total_limit)
out["m9.reg5_of_resources_pct"] <- sprintf("%.1f", total_limit / resources * 100)
out["m9.committee_guess"] <- money(rules[["committee_guess"]])
out["m9.guess_over_reg5"] <- sprintf("%.0f", rules[["committee_guess"]] / total_limit)
for (when in c("nov16", "jan1")) {
  diffs <- as.numeric(rates[[paste0("farm_", when)]]) - as.numeric(rates[[paste0("r90_", when)]])
  out[paste0("m9.spread_", when, "_mean")] <- sprintf("%.2f", mean(diffs))
  out[paste0("m9.spread_", when, "_max")] <- sprintf("%.1f", max(diffs))
  out[paste0("m9.spread_", when, "_positive")] <- sprintf("%d", sum(diffs > 0))
}
out["m9.farm_jan1_rates"] <- sprintf("%d", length(unique(as.numeric(rates$farm_jan1))))
diffs_jan1 <- as.numeric(rates$farm_jan1) - as.numeric(rates$r90_jan1)
for (pair in list(c(1.0, "one"), c(0.5, "half"))) {
  names_ <- rates$bank[diffs_jan1 == as.numeric(pair[1])]
  n <- length(names_)
  out[paste0("m9.spread_jan1_", pair[2], "_banks")] <- paste0(paste(names_[-n], collapse = ", "), " and ", names_[n])
}
out["m9.r90_jan1_rates"] <- sprintf("%d", length(unique(as.numeric(rates$r90_jan1))))
peak <- which.max(index)
low <- which.min(index)
out["m9.sc_weeks"] <- sprintf("%d", nrow(weeks))
out["m9.sc_first"] <- weeks$date[1]
out["m9.sc_last"] <- weeks$date[nrow(weeks)]
out["m9.sc_peak_month"] <- MONTHS[peak]
out["m9.sc_peak_index"] <- sprintf("%.0f", index[peak])
out["m9.sc_low_month"] <- MONTHS[low]
out["m9.sc_low_index"] <- sprintf("%.0f", index[low])
for (m in 1:12) out[paste0("m9.sc_index_", tolower(substr(MONTHS[m], 1, 3)))] <- sprintf("%.0f", index[m])
for (i in seq_len(nrow(ym))) {
  out[paste0("m9.mm_", ym$year[i], "_", tolower(substr(MONTHS[ym$month[i]], 1, 3)))] <- sprintf("%.2f", ym$mean[i])
}
for (y in c(2024, 2025, 2026)) {
  w <- which(year == y)
  top <- w[which.max(value[w])]
  out[paste0("m9.sc_max_", y)] <- sprintf("%.0f", value[top])
  out[paste0("m9.sc_max_", y, "_date")] <- weeks$date[top]
  out[paste0("m9.sc_sep_", y)] <- sprintf("%.1f", ym$mean[ym$year == y & ym$month == 9])
  this_year <- ym[ym$year == y, ]
  this_year <- this_year[order(this_year$month), ]
  out[paste0("m9.sc_peak_month_", y)] <- MONTHS[this_year$month[which.max(this_year$mean)]]
}
out["m9.sc_dec16"] <- sprintf("%.0f", value[length(value)])
out["m9.seasonal_months_2026"] <- sprintf("%.0f", rules[["seasonal_months_2026"]])
out["m9.ag_months"] <- sprintf("%.0f", rules[["ag_months"]])
out["m9.seasonal_rate_2026"] <- sprintf("%.2f", rules[["seasonal_rate_2026"]])
out["m9.primary_rate_2026"] <- sprintf("%.2f", rules[["primary_rate_2026"]])
print_numbers(out)
