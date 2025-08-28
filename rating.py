########################
# Rating Products
########################

# - Average
# - Time-Based Weighted Average
# - User-Based Weighted Average
# - Weighted Rating


############################
# Uygulama: Kullanıcı ve Zaman Ağırlıklı Kurs Puanı Hesaplama
############################

from __future__ import annotations

import argparse
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.width", 500)
pd.set_option("display.expand_frame_repr", False)
pd.set_option("display.float_format", lambda x: "%.5f" % x)


def load_course_reviews(path: str) -> pd.DataFrame:
    """Read course reviews CSV from the given path."""
    return pd.read_csv(path)


def prepare_time_features(dataframe: pd.DataFrame, current_date: str = "2021-02-10 0:0:0") -> pd.DataFrame:
    """Ensure Timestamp is datetime and compute days since current_date."""
    df = dataframe.copy()
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    ref = pd.to_datetime(current_date)
    df["days"] = (ref - df["Timestamp"]).dt.days
    return df


###############
# Average
###############

def average_rating(dataframe: pd.DataFrame) -> float:
    return float(dataframe["Rating"].mean())


####################
# Time-Based Weighted Average
####################

def time_based_weighted_average(
    dataframe: pd.DataFrame, w1: int = 28, w2: int = 26, w3: int = 24, w4: int = 22
) -> float:
    return (
        dataframe.loc[dataframe["days"] <= 30, "Rating"].mean() * w1 / 100
        + dataframe.loc[(dataframe["days"] > 30) & (dataframe["days"] <= 90), "Rating"].mean() * w2 / 100
        + dataframe.loc[(dataframe["days"] > 90) & (dataframe["days"] <= 180), "Rating"].mean() * w3 / 100
        + dataframe.loc[dataframe["days"] > 180, "Rating"].mean() * w4 / 100
    )


##########################
# User-Based Weighted Average
##########################

def user_based_weighted_average(
    dataframe: pd.DataFrame, w1: int = 22, w2: int = 24, w3: int = 26, w4: int = 28
) -> float:
    return (
        dataframe.loc[dataframe["Progress"] <= 10, "Rating"].mean() * w1 / 100
        + dataframe.loc[(dataframe["Progress"] > 10) & (dataframe["Progress"] <= 45), "Rating"].mean() * w2 / 100
        + dataframe.loc[(dataframe["Progress"] > 45) & (dataframe["Progress"] <= 75), "Rating"].mean() * w3 / 100
        + dataframe.loc[dataframe["Progress"] > 75, "Rating"].mean() * w4 / 100
    )


########################
# Weighted Rating
########################

def course_weighted_rating(
    dataframe: pd.DataFrame, time_w: int = 50, user_w: int = 50
) -> float:
    return time_based_weighted_average(dataframe) * time_w / 100 + user_based_weighted_average(dataframe) * user_w / 100


def summarize_by_questions(dataframe: pd.DataFrame) -> pd.DataFrame:
    return dataframe.groupby("Questions Asked").agg({"Questions Asked": "count", "Rating": "mean"})


def main(csv_path: str, current_date: str = "2021-02-10 0:0:0") -> None:
    df_raw = load_course_reviews(csv_path)
    df = prepare_time_features(df_raw, current_date=current_date)

    print("Rows, Cols:", df.shape)
    print("Average Rating:", average_rating(df))
    print("Time-Weighted Average:", time_based_weighted_average(df))
    print("User-Weighted Average:", user_based_weighted_average(df))
    print("Weighted Course Rating (50/50):", course_weighted_rating(df))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute course rating metrics from a CSV file.")
    parser.add_argument("--csv", required=True, help="Path to course_reviews.csv")
    parser.add_argument("--date", default="2021-02-10 0:0:0", help="Reference date for time weights (YYYY-MM-DD or with time)")
    parser.add_argument("--time-w", type=float, default=50, help="Weight for time-based average (0-100)")
    parser.add_argument("--user-w", type=float, default=50, help="Weight for user-based average (0-100)")
    parser.add_argument("--summary", action="store_true", help="Print questions asked summary")

    args = parser.parse_args()

    df_raw = load_course_reviews(args.csv)
    df = prepare_time_features(df_raw, current_date=args.date)

    print("Rows, Cols:", df.shape)
    print("Average Rating:", average_rating(df))
    print("Time-Weighted Average:", time_based_weighted_average(df))
    print("User-Weighted Average:", user_based_weighted_average(df))
    print(
        "Weighted Course Rating (time/user):",
        course_weighted_rating(df, time_w=args.time_w, user_w=args.user_w),
    )

    if args.summary:
        print("\nQuestions Asked summary:")
        print(summarize_by_questions(df))
