from pydantic import BaseModel
from typing import List

class LoginRequest(BaseModel):
    username: str
    password: str

class AnswerItem(BaseModel):
    question_id: int
    selected_answer: str

class SubmitQuizRequest(BaseModel):
    quiz_type_id: int
    username: str
    answers: List[AnswerItem]