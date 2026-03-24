# JaneQ - Quiz Application

## Overview
JaneQ is a full-stack quiz web application built with React (frontend) and FastAPI (backend). It allows users to log in, select quiz categories, answer questions, and view results.

## Features
- User authentication (local demo users)
- Multiple quiz categories
- Step-by-step quiz navigation
- Score calculation with detailed results
- Export quiz results as JSON
- History of past attempts
- Countdown timer
- UI animations

## Tech Stack
- Frontend: React (Vite)
- Backend: FastAPI
- API communication: Axios

## How to Run (Local)

### Backend
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload


### Frontend
cd frontend
npm install
npm run dev