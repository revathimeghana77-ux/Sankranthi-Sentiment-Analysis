from src.llm import get_llm

try:
    llm = get_llm()

    response = llm.invoke(
        "Explain Sankranthi festival in South India in 3 sentences."
    )

    print("\nGemini Response:")
    print(response.content)

except Exception as e:
    print("Error connecting to Gemini:", e)