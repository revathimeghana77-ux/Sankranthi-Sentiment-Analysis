from langchain_google_genai import ChatGoogleGenerativeAI
from src.config import GOOGLE_API_KEY


def get_llm():

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=GOOGLE_API_KEY
    )

    return llm