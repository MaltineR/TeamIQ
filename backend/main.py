from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from graph import app as team_graph

load_dotenv()

api = FastAPI()

api.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalyzeRequest(BaseModel):
    team_info: str
    project_info: str
    weekly_update: str
    
@api.get("/")
def home():
    return {"message": "TeamIQ backend is running"}

@api.post("/analyze")
def analyze_project(data: AnalyzeRequest):
    result = team_graph.invoke({
        "team_info": data.team_info,
        "project_info": data.project_info,
        "weekly_update": data.weekly_update,
        "skill_analysis": "",
        "risk_analysis": "",
        "final_report": ""
    })

    return {"report": result["final_report"]}