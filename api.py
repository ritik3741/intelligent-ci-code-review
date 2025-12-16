from fastapi import FastAPI
from pydantic import BaseModel

from analyzer.oop_checker import OOPChecker
from analyzer.solid_checker import SolidChecker
from analyzer.report_generator import ReportGenerator

app = FastAPI(title="Intelligent CI Code Review Assistant")

# Request format
class CodeRequest(BaseModel):
    code: str

# Response format
class ReviewResponse(BaseModel):
    feedback: str


@app.post("/review", response_model=ReviewResponse)
def review_code(request: CodeRequest):
    oop_checker = OOPChecker()
    solid_checker = SolidChecker()
    report_generator = ReportGenerator()

    oop_issues = oop_checker.check(request.code)
    solid_issues = solid_checker.check(request.code)

    feedback = report_generator.generate(oop_issues, solid_issues)

    return {"feedback": feedback}
