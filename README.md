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
To improve comparability, the analysis is restricted to entire homes and apartments accommodating between two and four guests. Listings are divided into four city-specific price quartiles: Budget, Medium, High and Luxury.

![Figure 3: Price and Review Scores](reports/graph3.png)

Figure 3 illustrates median review scores and their interquartile ranges across price categories in Barcelona and Madrid.

- **Barcelona:** Higher prices are not consistently associated with better ratings. Budget accommodations achieve the highest median rating (4.75), compared to 4.74 for Luxury accommodations.
- **Madrid:** A positive relationship between price and ratings is observed, with median review scores increasing gradually from 4.69 in the Budget category to 4.79 in the Luxury category.
- **Rating dispersion:** Higher-priced accommodations generally display narrower interquartile ranges. This pattern is particularly clear in Madrid, where the IQR decreases from 0.36 to 0.26.

### Economic Conclusions

The results suggest that paying more does not necessarily guarantee better customer satisfaction. While Madrid exhibits a positive association between price and ratings, Barcelona does not follow the same pattern.

From a consumer perspective, price alone is an imperfect signal of accommodation quality. Budget accommodations can achieve similarly high or even higher ratings than premium alternatives.

From a host perspective, charging higher prices does not automatically translate into better guest evaluations. Improving service quality and customer experience may be more relevant for achieving higher ratings.

Finally, the analysis is descriptive rather than causal. Other factors, such as location, amenities, exact accommodation capacity and host service, may influence both prices and guest ratings.