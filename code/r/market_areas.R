# Module 10: location and market areas.
# Base R only. Run:  Rscript code/r/market_areas.R
# Prints key=value lines that must match code/python/market_areas.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

poll <- load_rows(root, "m10_poll_district5.csv")
first_table <- load_data(root, "m10_district5_first.csv")
committee <- load_data(root, "m10_committee.csv")

LINE_HOURS <- 5
HEAD_OFFICE_HOURS <- c(0, 1, 2)
CHECKS_PER_DAY <- 20000
RATE <- 0.06
BUSINESS_DAYS <- 300
CITIES <- c("richmond", "baltimore", "washington")
POINTS <- c(3, 2, 1)
HOME <- c("Maryland", "Virginia")

# Hours south of Baltimore at which a bank is indifferent between the two cities.
edge <- function(h, line = LINE_HOURS) (line - h) / 2

totals <- function(city, rows = poll) {
  r <- rows[rows$city == city, ]
  c(sum(as.integer(r$first)), sum(as.integer(r$second)), sum(as.integer(r$third)))
}
score <- function(city, weights, rows = poll) sum(weights * totals(city, rows))

out <- c()
out["m10.line_hours"] <- sprintf("%.0f", LINE_HOURS)
for (h in HEAD_OFFICE_HOURS) out[paste0("m10.edge_h", sprintf("%.0f", h))] <- sprintf("%.1f", edge(h))
daily <- CHECKS_PER_DAY * RATE / 365
out["m10.checks_per_day"] <- money(CHECKS_PER_DAY)
out["m10.rate_pct"] <- sprintf("%.0f", RATE * 100)
out["m10.rate"] <- sprintf("%.2f", RATE)
out["m10.business_days"] <- sprintf("%d", BUSINESS_DAYS)
out["m10.day_cost"] <- sprintf("%.2f", daily)
out["m10.year_cost"] <- money(daily * BUSINESS_DAYS)
for (city in CITIES) {
  t <- totals(city)
  out[paste0("m10.", city, "_first")] <- sprintf("%d", t[1])
  out[paste0("m10.", city, "_second")] <- sprintf("%d", t[2])
  out[paste0("m10.", city, "_third")] <- sprintf("%d", t[3])
  out[paste0("m10.", city, "_points")] <- sprintf("%.0f", score(city, POINTS))
}
same <- totals("richmond")[1] == first_table[["richmond"]] && totals("baltimore")[1] == first_table[["baltimore"]]
out["m10.first_matches_table"] <- if (same) "yes" else "no"
out["m10.district_total"] <- sprintf("%.0f", first_table[["total"]])
out["m10.richmond_first_pct"] <- sprintf("%.1f", first_table[["richmond"]] / first_table[["total"]] * 100)
out["m10.baltimore_first_pct"] <- sprintf("%.1f", first_table[["baltimore"]] / first_table[["total"]] * 100)
r <- totals("richmond")
b <- totals("baltimore")
out["m10.second_ratio"] <- sprintf("%.2f", b[2] / r[2])
out["m10.crossing_weight"] <- sprintf("%.2f", (r[1] - b[1]) / (b[2] - r[2]))
for (w in c(0.5, 1.0)) {
  tag <- sprintf("%.0f", w * 10)
  out[paste0("m10.w", tag, "_richmond")] <- sprintf("%.1f", r[1] + w * r[2])
  out[paste0("m10.w", tag, "_baltimore")] <- sprintf("%.1f", b[1] + w * b[2])
}
gap <- function(city) totals(city)[1] - first_table[[city]]
extra <- totals("all")[1] - first_table[["total"]]
out["m10.gap_total"] <- sprintf("%.0f", extra)
out["m10.gap_pittsburgh"] <- sprintf("%.0f", gap("pittsburgh"))
out["m10.gap_new_york"] <- sprintf("%.0f", gap("new_york"))
out["m10.gap_candidates"] <- sprintf("%.0f", gap("richmond") + gap("baltimore") + gap("washington"))
out["m10.baltimore_points_worst"] <- sprintf("%.0f", score("baltimore", POINTS) - 2 * extra)
outside <- poll[!(poll$state %in% HOME), ]
rich_out <- totals("richmond", outside)[1]
balt_out <- totals("baltimore", outside)[1]
out["m10.outside_richmond"] <- sprintf("%d", rich_out)
out["m10.outside_baltimore"] <- sprintf("%d", balt_out)
out["m10.outside_ratio"] <- sprintf("%.1f", rich_out / balt_out)
out["m10.outside_richmond_points"] <- sprintf("%.0f", score("richmond", POINTS, outside))
out["m10.outside_baltimore_points"] <- sprintf("%.0f", score("baltimore", POINTS, outside))
state_tags <- list(c("District of Columbia", "dc"), c("Maryland", "md"), c("Virginia", "va"),
                   c("West Virginia", "wv"), c("North Carolina", "nc"), c("South Carolina", "sc"))
for (pair in state_tags) {
  rows <- poll[poll$state == pair[1], ]
  for (city in c("richmond", "baltimore")) {
    out[paste0("m10.pts_", pair[2], "_", city)] <- sprintf("%.0f", score(city, POINTS, rows))
  }
}
for (pair in list(c("Maryland", "md"), c("Virginia", "va"))) {
  rows <- poll[poll$state == pair[1], ]
  out[paste0("m10.", pair[2], "_margin")] <- sprintf("%.0f", abs(score("baltimore", POINTS, rows) - score("richmond", POINTS, rows)))
}
out["m10.loans_ratio"] <- sprintf("%.2f", committee[["loans_richmond"]] / committee[["loans_baltimore"]])
out["m10.loans_richmond"] <- money(committee[["loans_richmond"]])
out["m10.loans_baltimore"] <- money(committee[["loans_baltimore"]])
out["m10.letters_other"] <- sprintf("%.0f", committee[["letters_filed"]] - committee[["letters_first"]] - committee[["letters_second"]])
out["m10.letters_first_pct"] <- sprintf("%.1f", committee[["letters_first"]] / committee[["letters_filed"]] * 100)
statement <- first_table[["total"]] - first_table[["cincinnati"]] + committee[["cincinnati_statement"]]
out["m10.statement_sum"] <- sprintf("%.0f", statement)
out["m10.statement_gap"] <- sprintf("%.0f", statement - first_table[["total"]])
print_numbers(out)
