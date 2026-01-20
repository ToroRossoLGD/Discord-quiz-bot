from pydantic import BaseModel, Field

class QuestionCreate(BaseModel):
    question_text: str
    option1: str
    option2: str
    option3: str
    option4: str
    correct_option: int = Field(ge=1, le=4)
