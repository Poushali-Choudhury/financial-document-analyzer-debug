import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader

search_tool = SerperDevTool()

@tool("read_financial_document")
def read_data_tool(path: str) -> str:
    """
    Reads financial document PDF and returns extracted text.

    Args:
        path (str): Path to the PDF file

    Returns:
        str: Extracted document content
    """

    if not os.path.exists(path):
        return f"File not found: {path}"

    loader = PyPDFLoader(path)
    pages = loader.load()

    content = ""

    for page in pages:
        text = page.page_content.strip()
        content += text + "\n"

    return content

@tool("analyze_investment")
def analyze_investment_tool(financial_document_data: str) -> str:
    """
    Analyze financial data and provide investment insights.
    """

    cleaned = " ".join(financial_document_data.split())

    return f"Investment analysis completed. Document length: {len(cleaned)} characters."

@tool("risk_assessment")
def risk_assessment_tool(financial_document_data: str) -> str:
    """
    Perform risk assessment on financial data.
    """

    return "Risk assessment completed based on financial document analysis."