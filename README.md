# final_project
Programming I - Final Project: Airbnb Market Simulation and Data Analysis
## Part 2: Empirical Analysis. Does better quality command a higher price?

### Research Question
**Do Airbnb listings with higher review scores actually charge higher nightly prices, or is the relationship driven by property characteristics such as city and room type?**

### Datasets & Methodology (Data Preparation)
- **Data Sources:** Detailed listings datasets (`listings.csv.gz`) obtained from [Inside Airbnb](http://insideairbnb.com/get-the-data/) for **Barcelona** (snapshot date: `[17 september, 2026]`) and **Madrid** (snapshot date: `[17 september, 2026]`).
- **Cleaning & Filtering Pipeline (`notebooks/part2.ipynb`):**
  1. Combined both cities into a single dataset (`7,225` entire homes and `1,460` private rooms in Barcelona; `10,942` entire homes and `3,378` private rooms in Madrid after filtering).
  2. Standardized the `price` column from currency strings to numeric floats.
  3. Filtered out missing values in key columns (`price`, `review_scores_rating`, `room_type`, `accommodates`), removed unrealistic nightly rates (`<= 0` or `> 1000`), and restricted the sample to listings with at least `3` reviews (`number_of_reviews >= 3`) to avoid noisy rating averages.
- **Initial Descriptive Findings:** Across both cities, **Entire home/apt** listings have substantially higher median nightly prices (Barcelona: **233.00**, Madrid: **176.84**) than **Private room** listings (Barcelona: **111.52**, Madrid: **76.32**), while median review scores remain tightly clustered around **4.71–4.76** across all categories.

### Conditioning Analysis & Visualization
*(To be completed by Member 1 — conditioning by city/room type, `reports/graph3.png`, and final conclusions.)*