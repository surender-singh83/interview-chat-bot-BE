from fastapi import APIRouter
from services.question_generater import generate_question
from services.evaluator import evaluate_answer
from pydantic import BaseModel

class StartRequest(BaseModel):
    resume_text: str

router = APIRouter()

resume_data = ""
history = []

@router.post("/start")
def start_interview(req: StartRequest):
    print("DATA", req.resume_text)
    global resume_data
    resume_data = req.resume_text

    question = generate_question(resume_data)
    history.append(question)

    return {"quesiton": question}


class AnswerRequest(BaseModel):
    answer: str

@router.post("/answer")
def submit_answer(req: AnswerRequest):
    print("ANSWER", req.answer)

    global history

    if not history:
        return {"error": "Start interview first"}

    last_question = history[-1]

    feedback = evaluate_answer(last_question, req.answer)
    next_q = generate_question(resume_data, history)
    history.append(next_q)

    return {
        "feedback": feedback,
        "next_question": next_q
    }
