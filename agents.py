from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import websearch, scrap_url

from dotenv import load_dotenv
load_dotenv()

# Model Setup
llm = ChatOpenAI(model = "gpt-4o-mini" , tempretur = 0 )

# 1st agent
def build_search_agent():
    return create_agent(
        model= llm,
        tools=[websearch]
    )

#  2nd Agent
def build_reader_agent():
    return create_agent(
        model= llm,
        tools=[scrap_url]
    )