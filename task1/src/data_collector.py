import json
import os
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

from dotenv import load_dotenv
from langchain_tavily import TavilySearch


# Load environment variables
load_dotenv()


# State-wise search queries
STATE_QUERIES = {
    "Andhra Pradesh": [
        "Sankranthi 2027 Andhra Pradesh sugarcane harvest agriculture market retail demand"
    ],

    "Telangana": [
        "Sankranti 2027 Telangana festival retail markets agricultural harvest business"
    ],

    "Tamil Nadu": [
        "Pongal 2027 Tamil Nadu sugarcane paddy harvest tourism retail business demand"
    ],

    "Karnataka": [
        "Sankranti 2027 Karnataka Suggi festival agricultural markets sugarcane flowers retail"
    ],

    "Kerala": [
        "Makaravilakku 2027 Kerala Sabarimala pilgrimage tourism hotels business activity"
    ]
}


def normalize_url(url):
    """Normalize URLs to help remove duplicate articles."""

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


def collect_data():

    search = TavilySearch(
        max_results=5,
        topic="general"
    )

    collected_articles = []
    seen_urls = set()
    errors = []

    for state, queries in STATE_QUERIES.items():

        print(f"\nCollecting data for: {state}")

        for query in queries:

            try:
                response = search.invoke({"query": query})

                results = response.get("results", [])

                for article in results:

                    original_url = article.get("url", "")
                    normalized_url = normalize_url(original_url)

                    # Skip duplicate articles
                    if not normalized_url or normalized_url in seen_urls:
                        continue

                    seen_urls.add(normalized_url)

                    article_data = {
                        "state": state,
                        "search_query": query,
                        "title": article.get("title"),
                        "url": original_url,
                        "published_date": article.get("published_date"),
                        "content": article.get("content"),
                        "source_score": article.get("score")
                    }

                    collected_articles.append(article_data)

                print(f"Collected {len(results)} search results.")

            except Exception as error:

                errors.append({
                    "state": state,
                    "query": query,
                    "error": str(error)
                })

                print(f"Error collecting data for {state}: {error}")

    # Create output folder
    os.makedirs("data/raw", exist_ok=True)

    # Prepare final dataset
    final_data = {
        "project": "Sankranthi Business Sentiment Intelligence System",
        "festival": "Sankranthi / Pongal / Makara Sankranti",
        "collection_timestamp": datetime.now(timezone.utc).isoformat(),
        "total_articles": len(collected_articles),
        "articles": collected_articles,
        "collection_errors": errors
    }

    # Save JSON file
    output_path = "data/raw/sankranthi_search_results.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(final_data, file, indent=4, ensure_ascii=False)

    print("\n" + "=" * 50)
    print("DATA COLLECTION COMPLETED")
    print("=" * 50)
    print("Total unique articles:", len(collected_articles))
    print("Collection errors:", len(errors))
    print("Saved file:", output_path)

    return final_data


if __name__ == "__main__":
    collect_data()
