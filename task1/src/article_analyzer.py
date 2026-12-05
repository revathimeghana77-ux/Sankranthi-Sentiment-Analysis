import json
import os
import time

from src.llm import get_llm


INPUT_FILE = "data/processed/cleaned_articles.json"

OUTPUT_FILE = "data/processed/analyzed_articles.json"


def analyze_article(llm, article):

    prompt = f"""
You are a research analyst studying Sankranthi business sentiment
across South India for January 2027.

Analyze the following article.

ARTICLE DETAILS:

State: {article.get("state")}
Title: {article.get("title")}
URL: {article.get("url")}
Publication Date: {article.get("published_date")}
Content: {article.get("content")}

Evaluate the article and return ONLY valid JSON.

Use this structure:

{{
    "relevant_to_festival": true,
    "relevance_reason": "Short explanation",
    "state": "State name",
    "business_sectors": ["Retail", "Agriculture"],
    "information_type": [
        "Business",
        "Agriculture",
        "Culture",
        "Tourism"
    ],
    "time_period": "Historical / Current / 2027 / Unknown",
    "business_evidence": [
        "Evidence found in the article"
    ],
    "sentiment": "Positive / Negative / Neutral / Mixed / Insufficient Evidence",
    "sentiment_reason": "Explain the sentiment using article evidence",
    "confidence": 0.0
}}

IMPORTANT RULES:

- Use only information supported by the article.
- Never invent business facts or statistics.
- Do not assume historical information describes 2027.
- If publication timing is unknown, use Unknown.
- If there is insufficient evidence for sentiment, use
  Insufficient Evidence.
- Confidence must be between 0 and 1.
- Return valid JSON only.
"""

    response = llm.invoke(prompt)

    response_text = response.text.strip()

    # Handle JSON enclosed in markdown code fences
    if response_text.startswith("```"):
        response_text = response_text.split("\n", 1)[1]
        response_text = response_text.rsplit("```", 1)[0]

    return json.loads(response_text)


def analyze_articles():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        articles = json.load(file)

    llm = get_llm()

    analyzed_articles = []

    for index, article in enumerate(articles, start=1):

        print(
            f"\nAnalyzing article {index}/{len(articles)}:"
        )

        print(article["title"])

        try:

            analysis = analyze_article(llm, article)

            result = {
                **article,
                "ai_analysis": analysis
            }

            analyzed_articles.append(result)

            print("Analysis completed.")

        except (json.JSONDecodeError, KeyError) as error:

            print("Invalid AI response:", error)

        except Exception as error:

            print("Analysis failed:", error)

        # Small delay between requests
        time.sleep(2)

    os.makedirs("data/processed", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            analyzed_articles,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 50)
    print("ARTICLE ANALYSIS COMPLETED")
    print("=" * 50)

    print("Total articles:", len(articles))
    print("Successfully analyzed:", len(analyzed_articles))
    print("Failed analyses:", len(articles) - len(analyzed_articles))

    print("Saved file:", OUTPUT_FILE)


if __name__ == "__main__":
    analyze_articles()