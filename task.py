from crewai import Task
from agents import (
    financial_analyst,
    verifier,
    investment_advisor,
    risk_assessor
)
from tools import read_data_tool

verification_task = Task(
    description="""
    Verify the uploaded financial document located at {path}.
    Confirm that the document is readable and contains financial data.
    """,
    expected_output="Verification result with document validity.",
    agent=verifier,
    tools=[read_data_tool]
)

analysis_task = Task(
    description="""
    Analyze the financial document located at {path}.
    Extract key metrics such as revenue, profit, growth, and financial health.
    User query: {query}
    """,
    expected_output="Structured financial analysis summary.",
    agent=financial_analyst,
    tools=[read_data_tool]
)

investment_task = Task(
    description="""
    Based on the analysis, provide investment recommendations.
    Include buy, hold, or sell recommendation with reasoning.
    """,
    expected_output="Investment recommendation with justification.",
    agent=investment_advisor
)

risk_task = Task(
    description="""
    Assess risks present in the financial document located at {path}.
    Identify operational, financial, and market risks.
    """,
    expected_output="Risk assessment report.",
    agent=risk_assessor
)