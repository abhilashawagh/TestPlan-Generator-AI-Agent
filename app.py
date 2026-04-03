from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
from tools.generate_test_plan import fetch_ticket_data, generate_test_plan
import os

app = FastAPI(title="TestPlan AI Agent")

# Mount standard assets directory
app.mount("/static", StaticFiles(directory="static"), name="static")

class GenerationRequest(BaseModel):
    jira_email: str
    jira_api_key: str
    jira_domain: str
    jira_ticket_id: str
    execution_mode: str
    ollama_host: Optional[str] = "http://localhost:11434"
    model_name: Optional[str] = "llama3"

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

@app.post("/api/generate")
async def generate_plan(req: GenerationRequest):
    ticket_data = fetch_ticket_data(req.jira_email, req.jira_api_key, req.jira_domain, req.jira_ticket_id)
    if not ticket_data:
        raise HTTPException(status_code=400, detail="Failed to fetch Jira ticket data. Please check your credentials.")
    
    test_plan = generate_test_plan(ticket_data, req.ollama_host, req.model_name)
    if not test_plan:
        raise HTTPException(status_code=500, detail="LLM generation failed.")
        
    return {
        "test_plan_content": test_plan,
        "ticket_id": req.jira_ticket_id,
        "status": "success",
        "error_message": None
    }
