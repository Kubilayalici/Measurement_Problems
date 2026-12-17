# Measurement Problems: Course Rating

A plain average treats a 5-star review from someone who watched 2% of a course the same as one from someone who finished it, and a review from two years ago the same as last week's. This script computes a course score that weights recent reviews and reviews from users who progressed further more heavily.

Based on Udemy-style course review data (`course_reviews.csv`: `Rating`, `Timestamp`, `Progress`, `Questions Asked`, ...).

## Metrics

| Metric | How |
|---|---|
| Average | mean of all ratings |
| Time-based weighted average | reviews in the last 30 / 30-90 / 90-180 / 180+ days weighted 28 / 26 / 24 / 22% |
| User-based weighted average | reviews by progress 0-10 / 10-45 / 45-75 / 75-100% weighted 22 / 24 / 26 / 28% |
| Weighted course rating | time-based and user-based averages combined (50/50 by default) |

The bucket weights are a business choice; the functions take them as parameters so they can be changed.

## Run

```bash
pip install -r requirements.txt
python rating.py --csv course_reviews.csv --summary
```

Options:

- `--date "2021-02-10"`: reference date for the time buckets (the dataset ends on this date)
- `--time-w 60 --user-w 40`: change the mix of the two weighted averages (must add up to 100)
- `--summary`: number of reviews and average rating by number of questions asked

The functions (`time_based_weighted_average`, `user_based_weighted_average`, `course_weighted_rating`) can also be imported and used on any DataFrame with the same columns.
