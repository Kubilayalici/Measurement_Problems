# Measurement Problems — Course Rating Utilities

Portable and scriptable utilities to compute course rating metrics:

- Average rating
- Time-based weighted average (recent ratings weighted higher)
- User-based weighted average (by course progress buckets)
- Combined weighted rating

## Requirements

- Python 3.8+
- pandas

Install dependencies:

```
pip install pandas
```

## Usage

Run the CLI with your CSV path. The CSV must include columns: `Timestamp`, `Rating`, `Progress`, and `Questions Asked`.

```
python rating.py --csv path/to/course_reviews.csv [--date "2021-02-10 0:0:0"] [--time-w 50] [--user-w 50] [--summary]
```

### Example

```
python rating.py --csv datasets/course_reviews.csv --summary
```

Outputs include dataset shape, average, time-weighted, user-weighted, and combined rating. `--summary` prints an aggregation by `Questions Asked`.

