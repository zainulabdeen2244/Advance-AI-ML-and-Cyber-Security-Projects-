from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import AIRequest,ToolRequest
from agent import ai_analyze
from tools import run_tool
from reporter import generate_report
from memory import memory

app=FastAPI(title="Dr Hacker AI Backend")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])

@app.post("/ai")
def ai(req:AIRequest): return ai_analyze(req.prompt)

@app.post("/tool")
def tool(req:ToolRequest):
    logs,vulns,stats=run_tool(req.tool,req.target)
    return {"logs":logs,"vulnerabilities":vulns,"stats":stats}

@app.get("/report")
def report(): return generate_report()

@app.post("/reset")
def reset():
    memory.reset()
    return {"status":"reset"}
