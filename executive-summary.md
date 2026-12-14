# Executive summary: checkout button A/B test

**Bottom line:** The new design (variant) converted better in the test (11.38% vs 10.42%), but the difference is **not statistically significant** (p = 0.12). We **cannot yet say** the new design is better. Recommendation: keep the test running before rolling it out.

## Key numbers
| | Control | Variant |
|---|---|---|
| Users | 5,000 | 5,000 |
| Conversions | 521 | 569 |
| Conversion rate | 10.42% | 11.38% |
| Revenue per user | Rs 96.04 | Rs 101.34 |

- Lift: +0.96 percentage points (+9.2% relative)
- 95% confidence interval for the difference: -0.26 to +2.18 percentage points. It includes zero, so the real effect could be a small loss or a gain.

## Business impact (if the lift is real)
About 5 extra conversions per 500 visitors, or roughly Rs 5.30 more revenue per user. On 100,000 visitors a month, that would be about Rs 5.3 lakh a month. This is an estimate, not a promise, because of the uncertainty above.

## Chart
![Conversion rate by group](conversion-chart.png)

## Limitations and assumptions
- Sample data created for practice, not a real business test.
- Users were assumed to be randomly assigned and counted once.
- The test checks conversion only, not returns, cost or long-term behaviour.
- We looked at the result once, so there is no peeking issue here, but stopping early on a good-looking result would be risky.

## Recommendations and next steps
1. Do not roll out yet.
2. Keep the test running until each group has about 16,500 users (see `results.txt`), then test again.
3. Track revenue per user and return rate as well as conversion.
4. Decide the success rule before the next test (for example, at least +0.5 pp at 95% confidence).
