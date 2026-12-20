# Module 4: what a central bank does.
# Base R only. Run:  Rscript code/r/central_bank.R
# Prints key=value lines that must match code/python/central_bank.py.

here <- local({
  a <- commandArgs(trailingOnly = FALSE)
  dirname(normalizePath(sub("^--file=", "", a[grep("^--file=", a)])))
})
root <- normalizePath(file.path(here, "..", ".."))
source(file.path(here, "guide_data.R"))

# Part 1: a made-up bill (illustration).
FACE <- 10000; MONTHS <- 3
CUSTOMER_RATE <- 0.06; CALM_RATE <- 0.05; PANIC_RATE <- 0.07
# Part 2: a made-up lender choosing between two money markets.
SUM <- 100000; FOREIGN_RATE <- 0.04; SHIP_COST <- 0.005
BOE_RATES <- c(0.045, 0.07)

boe <- load_rows(root, "m04_boe_1907.csv")
rownames(boe) <- boe$key

discount <- function(face, rate, months = MONTHS) face - face * rate * months / 12
extra_interest <- function(london, foreign = FOREIGN_RATE, months = MONTHS) SUM * (london - foreign) * months / 12
bullion <- function(k) as.numeric(boe[k, "bullion_thousand_gbp"])
day <- function(k) as.Date(boe[k, "date"])
whole <- function(x) formatC(round(x), format = "f", digits = 0, big.mark = ",")

to_customer <- discount(FACE, CUSTOMER_RATE)
calm <- discount(FACE, CALM_RATE)
panic <- discount(FACE, PANIC_RATE)
cost <- SUM * SHIP_COST

out <- c(
  "m4.face" = money(FACE),
  "m4.to_customer" = money(to_customer),
  "m4.calm" = money(calm),
  "m4.panic" = money(panic),
  "m4.calm_gain" = money(calm - to_customer),
  "m4.panic_loss" = money(to_customer - panic),
  "m4.ship_cost" = whole(cost),
  "m4.breakeven_gap" = sprintf("%.1f", SHIP_COST / (MONTHS / 12) * 100)
)
for (r in BOE_RATES) out[paste0("m4.extra_", round(r * 1000))] <- whole(extra_interest(r))

fall <- bullion("oct31") - bullion("nov07")
rise_dec <- bullion("dec11") - bullion("nov07")
rise_jan <- bullion("jan_end") - bullion("nov07")
days_dec <- as.numeric(day("dec11") - day("nov07"))
for (k in c("oct31", "nov07", "dec11", "jan_end")) out[paste0("m4.gold_", k, "_m")] <- sprintf("%.1f", bullion(k) / 1000)
out["m4.fall_m"] <- sprintf("%.1f", fall / 1000)
out["m4.fall_pct"] <- sprintf("%.1f", fall / bullion("oct31") * 100)
out["m4.rise_dec_m"] <- sprintf("%.1f", rise_dec / 1000)
out["m4.rise_dec_pct"] <- sprintf("%.1f", rise_dec / bullion("nov07") * 100)
out["m4.rise_jan_m"] <- sprintf("%.1f", rise_jan / 1000)
out["m4.rise_jan_pct"] <- sprintf("%.1f", rise_jan / bullion("nov07") * 100)
out["m4.oct_to_jan_pct"] <- sprintf("%.1f", (bullion("jan_end") / bullion("oct31") - 1) * 100)
out["m4.days_dec"] <- sprintf("%.0f", days_dec)
out["m4.per_week_m"] <- sprintf("%.1f", rise_dec / days_dec * 7 / 1000)
out["m4.days_at_45"] <- sprintf("%.0f", as.numeric(day("oct31") - day("aug15")))
out["m4.proportion_rise"] <- sprintf("%.1f",
  as.numeric(boe["jan_end", "reserve_proportion_pct"]) - as.numeric(boe["nov07", "reserve_proportion_pct"]))
print_numbers(out)
