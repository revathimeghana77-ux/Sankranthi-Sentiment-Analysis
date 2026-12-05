import json
from collections import Counter

INPUT_FILE = "data/processed/analyzed_articles.json"


def generate_report():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        articles = json.load(file)

    sentiments = Counter()
    relevance = Counter()
    time_periods = Counter()
    states = Counter()
    confidence_scores = []

    for article in articles:

        analysis = article.get("ai_analysis", {})

        sentiments[analysis.get("sentiment", "Unknown")] += 1

        relevant = analysis.get("relevant_to_festival", False)
        relevance["Relevant" if relevant else "Not Relevant"] += 1

        time_periods[analysis.get("time_period", "Unknown")] += 1

        states[article.get("state", "Unknown")] += 1

        confidence = analysis.get("confidence")

        if isinstance(confidence, (int, float)):
            confidence_scores.append(confidence)

    print("\n" + "=" * 50)
    print("AI ANALYSIS SUMMARY REPORT")
    print("=" * 50)

    print("\nTotal Articles:", len(articles))

    print("\nSentiment Distribution:")
    for sentiment, count in sentiments.items():
        print(f"{sentiment}: {count}")

    print("\nFestival Relevance:")
    for category, count in relevance.items():
        print(f"{category}: {count}")

    print("\nInformation Time Period:")
    for period, count in time_periods.items():
        print(f"{period}: {count}")

    print("\nArticles by State:")
    for state, count in states.items():
        print(f"{state}: {count}")

    if confidence_scores:
        average = sum(confidence_scores) / len(confidence_scores)
        print("\nAverage AI Confidence:", round(average, 2))

    print("\n" + "=" * 50)


if __name__ == "__main__":
    generate_report()