import json
import os
import re
from urllib.parse import urlsplit, urlunsplit


INPUT_FILE = "data/raw/sankranthi_search_results.json"

OUTPUT_FILE = "data/processed/cleaned_articles.json"

REPORT_FILE = "data/processed/data_quality_report.json"


# Keywords used to identify article categories
CATEGORY_KEYWORDS = {
    "business": [
        "business", "market", "retail", "sales", "demand",
        "shopping", "consumer", "trade", "revenue", "spending",
        "prices", "fmcg", "textile", "gold"
    ],

    "agriculture": [
        "agriculture", "harvest", "farmer", "farming",
        "sugarcane", "paddy", "rice", "crop", "cultivation",
        "mandi", "agricultural", "groundnut"
    ],

    "culture": [
        "festival", "tradition", "culture", "ritual",
        "sankranti", "sankranthi", "pongal",
        "makar sankranti", "ellu-bella"
    ],

    "tourism": [
        "tourism", "travel", "hotel", "pilgrimage",
        "visitor", "tourist", "accommodation",
        "transport", "sabarimala"
    ]
}


def normalize_url(url):
    """Normalize URLs for duplicate detection."""

    if not url:
        return ""

    parts = urlsplit(url)

    return urlunsplit((
        parts.scheme.lower(),
        parts.netloc.lower().removeprefix("www."),
        parts.path.rstrip("/"),
        "",
        ""
    ))


def identify_categories(text):
    """Identify article categories using keyword matching."""

    text = text.lower()

    categories = []

    for category, keywords in CATEGORY_KEYWORDS.items():

        if any(keyword in text for keyword in keywords):
            categories.append(category)

    return categories if categories else ["other"]


def clean_text(text):
    """Remove unnecessary spaces and line breaks."""

    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def clean_data():

    # Load raw data
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        raw_data = json.load(file)

    articles = raw_data.get("articles", [])

    cleaned_articles = []
    seen_urls = set()

    # Quality statistics
    missing_titles = 0
    missing_urls = 0
    missing_content = 0
    short_articles = 0
    duplicate_articles = 0
    missing_dates = 0

    for article in articles:

        title = clean_text(article.get("title", ""))
        content = clean_text(article.get("content", ""))
        url = article.get("url", "")
        published_date = article.get("published_date")

        # Check missing values
        if not title:
            missing_titles += 1

        if not url:
            missing_urls += 1

        if not content:
            missing_content += 1

        if not published_date:
            missing_dates += 1

        # Remove articles without a URL
        if not url:
            continue

        # Remove duplicate URLs
        normalized_url = normalize_url(url)

        if normalized_url in seen_urls:
            duplicate_articles += 1
            continue

        seen_urls.add(normalized_url)

        # Remove articles without useful content
        if len(content) < 100:
            short_articles += 1
            continue

        # Combine title and content for categorisation
        combined_text = f"{title} {content}"

        categories = identify_categories(combined_text)

        cleaned_article = {
            "state": article.get("state"),
            "title": title,
            "url": url,
            "published_date": published_date,
            "content": content,
            "source_score": article.get("source_score"),
            "categories": categories,
            "content_length": len(content)
        }

        cleaned_articles.append(cleaned_article)

    # Create output directory
    os.makedirs("data/processed", exist_ok=True)

    # Save cleaned articles
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            cleaned_articles,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Generate quality report
    quality_report = {
        "total_raw_articles": len(articles),
        "total_cleaned_articles": len(cleaned_articles),
        "missing_titles": missing_titles,
        "missing_urls": missing_urls,
        "missing_content": missing_content,
        "missing_publication_dates": missing_dates,
        "duplicate_articles": duplicate_articles,
        "short_articles_removed": short_articles,
        "articles_by_state": {},
        "articles_by_category": {}
    }

    # Count articles by state
    for article in cleaned_articles:

        state = article["state"]

        quality_report["articles_by_state"][state] = (
            quality_report["articles_by_state"].get(state, 0) + 1
        )

        # Count articles by category
        for category in article["categories"]:

            quality_report["articles_by_category"][category] = (
                quality_report["articles_by_category"].get(category, 0) + 1
            )

    # Save quality report
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            quality_report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Display results
    print("\n" + "=" * 50)
    print("DATA CLEANING COMPLETED")
    print("=" * 50)

    print("Raw articles:", len(articles))
    print("Cleaned articles:", len(cleaned_articles))
    print("Duplicate articles:", duplicate_articles)
    print("Short articles removed:", short_articles)

    print("\nMissing Values:")
    print("Missing titles:", missing_titles)
    print("Missing URLs:", missing_urls)
    print("Missing content:", missing_content)
    print("Missing publication dates:", missing_dates)

    print("\nArticles by State:")

    for state, count in quality_report["articles_by_state"].items():
        print(f"{state}: {count}")

    print("\nArticles by Category:")

    for category, count in quality_report["articles_by_category"].items():
        print(f"{category}: {count}")

    print("\nSaved files:")
    print(OUTPUT_FILE)
    print(REPORT_FILE)

    return quality_report


if __name__ == "__main__":
    clean_data()