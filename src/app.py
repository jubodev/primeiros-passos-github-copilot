"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
   "Futebol": {
      "description": "Treinamento de futebol e partidas amistosas",
      "schedule": "Terças e quintas, 16h30 - 17h30",
      "max_participants": 22,
      "participants": ["lucas@mergington.edu"]
   },
   "Voleibol": {
      "description": "Treinamento de voleibol e competições",
      "schedule": "Segundas e quartas, 15h30 - 16h30",
      "max_participants": 12,
      "participants": ["ana@mergington.edu"]
   },
   "Teatro": {
      "description": "Aulas de interpretação e apresentações teatrais",
      "schedule": "Quartas, 15h - 16h30",
      "max_participants": 15,
      "participants": ["isabella@mergington.edu"]
   },
   "Artes Visuais": {
      "description": "Desenho, pintura e escultura",
      "schedule": "Sextas, 14h - 15h30",
      "max_participants": 18,
      "participants": ["gabriel@mergington.edu"]
   },
   "Clube de Debate": {
      "description": "Desenvolvimento de habilidades de oratória e argumentação",
      "schedule": "Terças, 16h - 17h",
      "max_participants": 20,
      "participants": ["victoria@mergington.edu"]
   },
   "Clube de Ciências": {
      "description": "Experimentos e projetos científicos",
      "schedule": "Quintas, 14h30 - 15h30",
      "max_participants": 16,
      "participants": ["alexander@mergington.edu"]
   },
   "Clube de Xadrez": {
      "description": "Aprenda estratégias e participe de torneios de xadrez",
      "schedule": "Sextas, 15h30 - 17h",
      "max_participants": 12,
      "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
   },
   "Aula de Programação": {
      "description": "Aprenda fundamentos de programação e desenvolva projetos de software",
      "schedule": "Terças e quintas, 15h30 - 16h30",
      "max_participants": 20,
      "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
   },
   "Educação Física": {
      "description": "Educação física e atividades esportivas",
      "schedule": "Segundas, quartas e sextas, 14h - 15h",
      "max_participants": 30,
      "participants": ["john@mergington.edu", "olivia@mergington.edu"]
   }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    #    Validar se o estudante já está inscrito
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")

    # Get the specificy activity
    activity = activities[activity_name]

    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} inscrito(a) em {activity_name} com sucesso"}
