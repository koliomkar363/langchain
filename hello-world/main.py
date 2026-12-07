from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# from langchain_ollama import ChatOllama


# Locate repository root
ROOT_DIR = Path(__file__).resolve().parent.parent

# Load shared environment variables
load_dotenv(ROOT_DIR / ".env")


def main():
	print("Hello from langchain-course!")


if __name__ == "__main__":
	main()
