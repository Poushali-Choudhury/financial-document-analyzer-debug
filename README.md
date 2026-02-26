# Financial Document Analyzer - Debug Assignment

## Project Overview

A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Install Required Libraries

```sh
pip install -r requirement.txt
```

### Sample Document

The system analyzes financial documents like Tesla's Q2 2025 financial update.

**To add Tesla's financial document:**

1. Download the Tesla Q2 2025 update from: https://www.tesla.com/sites/default/files/downloads/TSLA-Q2-2025-Update.pdf
2. Save it as `data/sample.pdf` in the project directory
3. Or upload any financial PDF through the API endpoint

**Note:** Current `data/sample.pdf` is a placeholder - replace with actual Tesla financial document for proper testing.

# You're All Not Set!

🐛 **Debug Mode Activated!** The project has bugs waiting to be squashed - your mission is to fix them and bring it to life.

## Debugging Instructions

1. **Identify the Bug**: Carefully read the code in each file and understand the expected behavior. There is a bug in each line of code. So be careful.
2. **Fix the Bug**: Implement the necessary changes to fix the bug.
3. **Test the Fix**: Run the project and verify that the bug is resolved.
4. **Repeat**: Continue this process until all bugs are fixed.

## Expected Features

- Upload financial documents (PDF format)
- AI-powered financial analysis
- Investment recommendations
- Risk assessment
- Market insights

## Bugs and Fixes

1. **Dependency Conflicts (CrewAI, LangChain, OpenTelemetry)**

# Issue

- Multiple package version conflicts occurred:
- langchain-openai required newer langchain-core
- crewai required newer opentelemetry-sdk
- google-ai-generativelanguage conflicted with google-api-core

# Fix

- Creating a clean virtual environment
- Installing only required minimal dependencies
- Removing unnecessary packages

2. **PDF Loader Failure**

# Issue

- PDF reading failed with undefined Pdf loader.

# Fix

- Replaced with LangChain community loader:
- from langchain_community.document_loaders import PyPDFLoader

3. **Blocking FastAPI Server During AI Processing**

# Issue

- API became unresponsive during CrewAI execution.

# Fix

- Moved execution to background thread:
- result = await asyncio.to_thread(run_financial_analysis, input)

4. **File Not Passed Correctly to Agent**

# Issue

- Agent analyzed default file instead of uploaded file.

# Fix

- Extracted PDF text before Crew execution:
- document_text = FinancialDocumentTool.read_pdf(file_path) and passed to Crew:
- query + "\n\nDocument:\n" + document_text
