"""Basic analysis and visualizations for the scraped book dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path("data/books_dataset.csv")
OUTPUT_DIR = Path("output")


def main():
    if not DATA_FILE.exists():
        print("Dataset not found. Run: python scraper.py")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(DATA_FILE)

    print("\n========== DATASET OVERVIEW ==========")
    print(f"Total books: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    print("\nFirst five records:")
    print(df.head().to_string(index=False))
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nAverage rating:", round(df["rating"].mean(), 2))
    print("\nBooks by category:")
    print(df["category"].value_counts().head(10))

    # Convert prices such as '£51.77' to numeric values for analysis.
    df["price_numeric"] = (
    df["price"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
    .astype(float)
)
    
    print("\nAverage book price: £", round(df["price_numeric"].mean(), 2))
    print("Highest book price: £", round(df["price_numeric"].max(), 2))
    print("Lowest book price: £", round(df["price_numeric"].min(), 2))

    # Chart 1: number of books in the ten most common categories.
    category_counts = df["category"].value_counts().head(10)
    category_counts.plot(kind="bar", figsize=(11, 5))
    plt.title("Top 10 Categories by Number of Books")
    plt.xlabel("Category")
    plt.ylabel("Number of books")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "category_counts.png")
    plt.close()

    # Chart 2: distribution of ratings.
    df["rating"].value_counts().sort_index().plot(
        kind="bar", figsize=(8, 5)
    )
    plt.title("Book Rating Distribution")
    plt.xlabel("Rating (1 to 5)")
    plt.ylabel("Number of books")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "rating_distribution.png")
    plt.close()

    # Save a cleaned analysis-ready file.
    df.to_csv(OUTPUT_DIR / "books_analysis_ready.csv", index=False)
    print("\n[SUCCESS] Charts and analysis-ready dataset saved in output/.")


if __name__ == "__main__":
    main()
