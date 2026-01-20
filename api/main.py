from fastapi import FastAPI, HTTPException
from database import get_db
from models import QuestionCreate

app = FastAPI(title="Quiz Bot API")

@app.post("/questions")
def add_question(q: QuestionCreate):
    db = get_db()
    cursor = db.cursor()

    query = """
    INSERT INTO questions
    (question_text, option1, option2, option3, option4, correct_option)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(query, (
        q.question_text,
        q.option1,
        q.option2,
        q.option3,
        q.option4,
        q.correct_option
    ))

    db.commit()
    cursor.close()
    db.close()

    return {"status": "ok", "message": "Question added"}
