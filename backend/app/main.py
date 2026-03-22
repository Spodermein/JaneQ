from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.data import MCQ_TYPES, QUESTIONS
from app.models import LoginRequest, SubmitQuizRequest
import requests
import json
import os
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

EXPORT_DIR = "app/exports"
os.makedirs(EXPORT_DIR, exist_ok=True)

@app.get("/")
def root():
    return {"message": "JaneQ backend is running"}

@app.post("/login")
def login(data: LoginRequest):
    demo_users = [
        {
            "username": "admin",
            "password": "admin123",
            "firstName": "Admin",
            "lastName": "User"
        },
        {
            "username": "khoa",
            "password": "123456",
            "firstName": "Khoa",
            "lastName": "Nguyen"
        }
    ]

    matched_user = next(
        (
            user for user in demo_users
            if user["username"] == data.username and user["password"] == data.password
        ),
        None
    )

    if not matched_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "user": {
            "username": matched_user["username"],
            "firstName": matched_user["firstName"],
            "lastName": matched_user["lastName"],
            "token": "local-demo-token"
        }
    }


@app.get("/quiz-types")
def get_quiz_types():
    return MCQ_TYPES

@app.get("/questions/{quiz_type_id}")
def get_questions(quiz_type_id: int):
    if quiz_type_id not in QUESTIONS:
        raise HTTPException(status_code=404, detail="Quiz type not found")

    safe_questions = []
    for q in QUESTIONS[quiz_type_id]:
        safe_questions.append({
            "id": q["id"],
            "question": q["question"],
            "options": q["options"]
        })
    return safe_questions

@app.post("/submit")
def submit_quiz(data: SubmitQuizRequest):
    if data.quiz_type_id not in QUESTIONS:
        raise HTTPException(status_code=404, detail="Quiz type not found")

    question_map = {q["id"]: q for q in QUESTIONS[data.quiz_type_id]}
    score = 0
    results = []

    for answer in data.answers:
        question = question_map.get(answer.question_id)
        if not question:
            continue

        is_correct = answer.selected_answer == question["correct_answer"]
        if is_correct:
            score += 1

        results.append({
            "question_id": answer.question_id,
            "question": question["question"],
            "selected_answer": answer.selected_answer,
            "correct_answer": question["correct_answer"],
            "is_correct": is_correct
        })

    export_data = {
        "username": data.username,
        "quiz_type_id": data.quiz_type_id,
        "submitted_at": datetime.now().isoformat(),
        "score": score,
        "total": len(QUESTIONS[data.quiz_type_id]),
        "results": results
    }

    filename = f"{data.username}_{data.quiz_type_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
    filepath = os.path.join(EXPORT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=4)

    return {
        "score": score,
        "total": len(QUESTIONS[data.quiz_type_id]),
        "results": results,
        "export_file": filename
    }


@app.get("/history/{username}")
def get_history(username: str):
    files = os.listdir(EXPORT_DIR)
    user_files = [f for f in files if f.startswith(username)]

    history = []

    for filename in user_files:
        filepath = os.path.join(EXPORT_DIR, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            history.append({
                "filename": filename,
                "score": data["score"],
                "total": data["total"],
                "submitted_at": data["submitted_at"]
            })

    return history