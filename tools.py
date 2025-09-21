import os
from dotenv import load_dotenv
# --- THIS IS THE CORRECTED IMPORT LINE ---
from langchain_community.tools.tavily_search import TavilySearchResults
from bs4 import BeautifulSoup
import requests
from langchain.tools import tool

# Load the .env file from within this file
load_dotenv()

# The scrape_website tool
@tool
def scrape_website(url: str) -> str:
    """
    Scrapes the text content from a given URL.
    """
    print(f"\n---\nTOOL USED: Scraping text from URL: {url}\n---\n")
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = [p.get_text() for p in soup.find_all('p')]
        return " ".join(paragraphs)
    except Exception as e:
        return f"Error scraping website: {e}"


# The web_search tool, now configured correctly
web_search = TavilySearchResults(
    max_results=5,
)

web_search.name = "web_search"
web_search.description = """
Performs a web search to find corroborating sources.
"""

