from fastapi import FastAPI
from pydantic import BaseModel
from app.reviewer import review_code

app = FastAPI(title="DeepReview-Agent")


class CodeRequest(BaseModel):
    code: str


@app.post("/review")
def review(req: CodeRequest):

    result = review_code(req.code)

    return {
        "review": result
    }