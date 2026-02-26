import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent
from langchain_openai import ChatOpenAI

from tools import read_data_tool, search_tool

# LLM initialization
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents accurately and extract meaningful financial insights.",
    backstory="Expert CFA with deep experience in corporate finance and financial statement analysis.",
    verbose=True,
    memory=True,
    tools=[read_data_tool],
    llm=llm
)

verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify uploaded financial documents for validity and readability.",
    backstory="Compliance expert specializing in financial document validation.",
    verbose=True,
    memory=True,
    tools=[read_data_tool],
    llm=llm
)

investment_advisor = Agent(
    role="Investment Advisor",
    goal="Provide data-driven investment recommendations based on financial analysis.",
    backstory="Professional investment advisor with experience in equity research.",
    verbose=True,
    memory=True,
    llm=llm
)

risk_assessor = Agent(
    role="Risk Analyst",
    goal="Assess financial and market risks using financial document data.",
    backstory="Financial risk expert specializing in corporate and market risk analysis.",
    verbose=True,
    memory=True,
    llm=llm
)