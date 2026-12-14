# A/B test analysis

## What I did
Analysed a sample A/B test (10,000 users, control vs variant) with Python (pandas, scipy). I compared conversion rates, ran a two-proportion z-test, calculated a 95% confidence interval, estimated revenue impact and the sample size needed, and wrote a one-page executive summary using BLUF (bottom line up front).

## Files
- `ab_test_data.csv` the data (sample)
- `analysis.py` the code
- `results.txt` the output of the code
- `conversion-chart.png` the chart
- `executive-summary.md` the summary for decision makers
- `screenshots/` my screenshots of running the code

## How to run
`pip install pandas scipy matplotlib` then `python analysis.py`

## Choices I made
(explain in your own words: why a z-test for proportions, why a confidence interval, why the recommendation is "keep testing")

## One thing I would do differently
(write one thing in your own words)
