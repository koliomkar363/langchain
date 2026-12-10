import os
from pathlib import Path

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
# from tavily import TavilyClient


# Locate repository root
ROOT_DIR = Path(__file__).resolve().parent.parent

# Load shared environment variables
load_dotenv(ROOT_DIR / ".env", override=True)


# tavily = TavilyClient()

# @tool
# def search(query: str) -> str:
# 	"""
# 	Tool that searches over internet
# 	Args:
# 		query: The query to search for
# 	Returns:
# 		The search result
# 	"""
# 	print(f"Searching for {query}")
# 	return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-5")
# tools = [search]
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
	print("Hello from search-agent!")
	result = agent.invoke({"messages": HumanMessage(content="search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details")})
	print(result)


if __name__ == "__main__":
	main()
