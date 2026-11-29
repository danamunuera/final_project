# final_project
Programming I. Final Project: Airbnb Market Simulation and Data Analysis

## Group Members
- **Dana Munuera** — `@danamunuera`
- **Sara Torguet** — `@saratorguet01-ui`
- **Cesc Busquets** — `@ceskus-netizen`
- **Aleix Escobosa** — `@a-escobosa`

## Overview
- **Part 1 (`src/final_project/` and `main.py`):** Simulates an Airbnb market on a 10x10 city grid over 180 monthly steps and generates `reports/graph1.png` and `reports/graph2_v0.png`.
- **Part 2 (`notebooks/part2.ipynb`):** Compares nightly prices and review scores across price quartiles for entire homes (2–4 guests) in Barcelona and Madrid, generating `reports/graph3.png`.

## Part 2. Empirical Analysis: Does better quality go together with a higher price?

### Question
**Do Airbnb listings with higher review scores actually charge higher prices, or is the relationship driven by property characteristics (ex: city and room type)?**

### Datasets (Inside Airbnb from September 17, 2026)
Download the following files and save them inside the `data/` folder before running `notebooks/part2.ipynb`:
- **Barcelona (`barcelona.csv.gz`):** https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz
- **Madrid (`madrid.csv.gz`):** https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/data/listings.csv.gz

![Figure 3: Price and Review Scores](reports/graph3.png)

### Conclusions
The results suggest that paying more does not necessarily guarantee better customer satisfaction. While Madrid exhibits a positive association between price and ratings, Barcelona does not follow the same pattern.
