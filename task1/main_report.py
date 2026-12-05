import json
import os
from collections import Counter, defaultdict

INPUT_FILE = "data/processed/analyzed_articles.json"
OUTPUT_FILE = "output/sankranthi_final_report.json"


def generate_final_report():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        articles = json.load(file)

    state_data = defaultdict(list)
    overall_sentiment = Counter()
    overall_sectors = Counter()

    for article in articles:

        analysis = article.get("ai_analysis", {})
        state = article.get("state", "Unknown")

        sentiment = analysis.get("sentiment", "Unknown")

        overall_sentiment[sentiment] += 1

        for sector in analysis.get("business_sectors", []):
            overall_sectors[sector] += 1

        state_data[state].append({
            "title": article.get("title"),
            "sentiment": sentiment,
            "relevant": analysis.get("relevant_to_festival"),
            "sectors": analysis.get("business_sectors", []),
            "time_period": analysis.get("time_period"),
            "evidence": analysis.get("business_evidence", []),
            "confidence": analysis.get("confidence")
        })

    regional_results = {}

    for state, records in state_data.items():

        sentiment_count = Counter(
            record["sentiment"] for record in records
        )

        regional_results[state] = {
            "total_articles": len(records),
            "sentiment_distribution": dict(sentiment_count),
            "articles": records
        }

    final_report = {
        "project": "Sankranthi Business Sentiment Intelligence System",
        "festival": "Sankranthi / Pongal / Makara Sankranti",
        "target_year": 2027,
        "total_articles_analyzed": len(articles),
        "overall_sentiment": dict(overall_sentiment),
        "business_sector_mentions": dict(overall_sectors),
        "regional_analysis": regional_results,
        "limitations": [
            "Publication dates were missing for all collected articles.",
            "Historical information should not be treated as a 2027 forecast.",
            "Sentiment reflects collected article content, not actual sales data.",
            "AI-generated findings require verification against original sources."
        ]
    }

    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(final_report, file, indent=4, ensure_ascii=False)

    print("\nFINAL REPORT GENERATED SUCCESSFULLY")
    print("=" * 45)
    print("Articles analyzed:", len(articles))
    print("States covered:", len(regional_results))

    print("\nOverall Sentiment:")

    for sentiment, count in overall_sentiment.items():
        print(f"{sentiment}: {count}")

    print("\nRegional Coverage:")

    for state, records in regional_results.items():
        print(f"{state}: {records['total_articles']} articles")

    print("\nBusiness Sectors:")

    for sector, count in overall_sectors.items():
        print(f"{sector}: {count}")

    print("\nFinal report saved:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_final_report()