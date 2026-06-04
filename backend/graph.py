from typing import TypedDict
from pathlib import Path

from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(Path(__file__).parent / ".env")


class TeamState(TypedDict):
    team_info: str
    project_info: str
    weekly_update: str
    skill_analysis: str
    risk_analysis: str
    final_report: str



llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)


def analyze_skills(state: TeamState):
    prompt = f"""
Analyze the team skills for this project.

Team:
{state['team_info']}

Project:
{state['project_info']}

Find missing skills, strengths, and weak areas.
"""
    response = llm.invoke(prompt)
    return {"skill_analysis": response.content}


def analyze_risks(state: TeamState):
    prompt = f"""
Analyze project risks.

Project:
{state['project_info']}

Weekly update:
{state['weekly_update']}

Skill analysis:
{state['skill_analysis']}

Give risk level: Low, Medium, or High.
Explain the main risks.
"""
    response = llm.invoke(prompt)
    return {"risk_analysis": response.content}


def create_report(state: TeamState):
    prompt = f"""
Create a simple weekly AI project report.

Skill analysis:
{state['skill_analysis']}

Risk analysis:
{state['risk_analysis']}

Return:
1. Risk Level
2. Main Problems
3. Recommendations
4. Next Steps
"""
    response = llm.invoke(prompt)
    return {"final_report": response.content}


graph = StateGraph(TeamState)

graph.add_node("analyze_skills", analyze_skills)
graph.add_node("analyze_risks", analyze_risks)
graph.add_node("create_report", create_report)

graph.set_entry_point("analyze_skills")
graph.add_edge("analyze_skills", "analyze_risks")
graph.add_edge("analyze_risks", "create_report")
graph.add_edge("create_report", END)

app = graph.compile()