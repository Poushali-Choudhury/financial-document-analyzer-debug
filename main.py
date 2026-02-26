from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid

from crewai import Crew, Process

from agents import (
    financial_analyst,
    verifier,
    investment_advisor,
    risk_assessor
)

from task import (
    verification_task,
    analysis_task,
    investment_task,
    risk_task
)

app = FastAPI(title="Financial Document Analyzer")

def run_crew(query: str, file_path: str):

    crew = Crew(

        agents=[
            verifier,
            financial_analyst,
            investment_advisor,
            risk_assessor
        ],

        tasks=[
            verification_task,
            analysis_task,
            investment_task,
            risk_task
        ],

        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff({

        "query": query,
        "path": file_path

    })

    return result

@app.get("/")
async def root():

    return {"message": "Financial Document Analyzer API running"}

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document")
):

    file_id = str(uuid.uuid4())

    file_path = f"data/{file_id}.pdf"

    try:

        os.makedirs("data", exist_ok=True)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        result = run_crew(query, file_path)

        return {

            "status": "success",
            "analysis": str(result),
            "file": file.filename

        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == "__main__":

    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000
    )