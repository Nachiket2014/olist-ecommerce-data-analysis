
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed")


def review_analysis():

    reviews = pd.read_csv(
        DATA_PATH / "reviews_cleaned.csv"
    )

    # Remove records without a review score
    reviews = reviews.dropna(subset=["review_score"]).copy()

    reviews["review_score"] = pd.to_numeric(
        reviews["review_score"],
        errors="coerce"
    )

    reviews = reviews.dropna(subset=["review_score"])

    # Review score distribution
    score_counts = (
        reviews["review_score"]
        .value_counts()
        .sort_index()
    )

    total_reviews = len(reviews)
    average_score = reviews["review_score"].mean()

    positive_reviews = reviews[
        reviews["review_score"].isin([4, 5])
    ]

    negative_reviews = reviews[
        reviews["review_score"].isin([1, 2])
    ]

    print("\n===== REVIEW ANALYSIS =====")

    print("Total Reviews:", total_reviews)
    print("Average Review Score:", round(average_score, 2))

    print(
        "Positive Reviews (4-5):",
        len(positive_reviews)
    )

    print(
        "Negative Reviews (1-2):",
        len(negative_reviews)
    )

    print(
        "Positive Review Percentage:",
        round(len(positive_reviews) / total_reviews * 100, 2),
        "%"
    )

    print(
        "Negative Review Percentage:",
        round(len(negative_reviews) / total_reviews * 100, 2),
        "%"
    )

    print("\n===== REVIEW SCORE DISTRIBUTION =====")

    for score, count in score_counts.items():
        percentage = count / total_reviews * 100

        print(
            f"{int(score)} Stars: {count} "
            f"({percentage:.2f}%)"
        )

    # Monthly review trends
    reviews["review_creation_date"] = pd.to_datetime(
        reviews["review_creation_date"],
        errors="coerce"
    )

    monthly_reviews = reviews.dropna(
        subset=["review_creation_date"]
    ).copy()

    monthly_reviews["review_month"] = (
        monthly_reviews["review_creation_date"].dt.to_period("M")
    )

    monthly = monthly_reviews.groupby("review_month").agg(
        total_reviews=("review_id", "count"),
        average_rating=("review_score", "mean")
    ).reset_index()

    monthly["average_rating"] = monthly[
        "average_rating"
    ].round(2)

    print("\n===== MONTHLY REVIEW TRENDS =====")
    print(monthly.to_string(index=False))


if __name__ == "__main__":
    review_analysis()
