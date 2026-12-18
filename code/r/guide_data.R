# Read the guide's data files: one row per figure, with its source.
# Sourced by the module scripts; mirrors code/python/guide_data.py.

load_data <- function(root, name) {
  d <- read.csv(file.path(root, "data", name), stringsAsFactors = FALSE)
  v <- as.numeric(d$value)
  names(v) <- d$key
  v
}

load_dates <- function(root, name) {
  d <- read.csv(file.path(root, "data", name), stringsAsFactors = FALSE)
  v <- as.Date(d$date)
  names(v) <- d$key
  v
}

money <- function(x) paste0("$", formatC(round(x), format = "f", digits = 0, big.mark = ","))
millions <- function(x) paste0("$", formatC(x / 1e6, format = "f", digits = 1, big.mark = ","), " million")
pct <- function(x, places = 1) sprintf(paste0("%.", places, "f"), x * 100)

print_numbers <- function(out) cat(paste0(names(out), "=", out), sep = "\n")

load_rows <- function(root, name) {
  read.csv(file.path(root, "data", name), stringsAsFactors = FALSE, colClasses = "character")
}
