from langchain.tools import tool
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
import requests
from bs4 import BeautifulSoup

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def websearch(query: str) -> str:
    """Search the web for recent and relevant information"""

    results = tavily.search(query=query, max_results=3)

    out = []

    for r in results['results']:
        snippet = r.get('content', '')[:500]

        out.append(
            f"Title: {r.get('title')}\n"
            f"URL: {r.get('url')}\n"
            f"Snippet: {snippet}"
        )

    return "\n======\n".join(out)


@tool
def scrap_url(url: str) -> str:
    """Scrape and return clean content from a given URL"""

    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")

        for tag in soup(['script', 'style', 'nav', 'footer']):
            tag.decompose()

        return soup.get_text(separator=' ', strip=True)[:2000]

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"


print(scrap_url.invoke("https://www.geeksforgeeks.org/python/introduction-to-python/"))

# print(websearch.invoke("What are recent news of war?"))

#     return result
# print(websearch.invoke("what are recent news of war??"))
