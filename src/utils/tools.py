"""Search node implementation is kept in src.utils.nodes to avoid duplicate graph nodes."""
from langchain_tavily import TavilySearch

tavily_search = TavilySearch(max_results=3)
