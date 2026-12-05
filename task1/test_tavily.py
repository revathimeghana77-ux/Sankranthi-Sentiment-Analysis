from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

search = TavilySearch(
    max_results=5,
    topic="general"
)

queries = [
    # Andhra Pradesh
    "Sankranthi 2027 Andhra Pradesh sugarcane harvest agriculture market retail demand",

    # Telangana
    "Sankranti 2027 Telangana festival retail markets agricultural harvest business",

    # Tamil Nadu
    "Pongal 2027 Tamil Nadu sugarcane paddy harvest tourism retail business demand",

    # Karnataka
    "Sankranti 2027 Karnataka Suggi festival agricultural markets sugarcane flowers retail",

    # Kerala
    "Makaravilakku 2027 Kerala Sabarimala pilgrimage tourism hotels business activity"
]

seen_urls = set()

for query in queries:

    print("\n" + "=" * 80)
    print("SEARCH QUERY:", query)
    print("=" * 80)

    try:
        results = search.invoke({"query": query})

        for result in results.get("results", []):

            url = result.get("url", "")

            # Remove duplicate URLs
            if url in seen_urls:
                continue

            seen_urls.add(url)

            print("\nTitle:", result.get("title"))
            print("URL:", url)
            print("Date:", result.get("published_date"))
            print("Content:", result.get("content"))

    except Exception as error:
        print("Search error:", error)