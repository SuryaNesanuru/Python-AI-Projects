from pydantic import BaseModel, Field
from typing import List, Optional

class Improvement(BaseModel):
    line_number: Optional[int] = Field(None, description="The line number where improvement is suggested")
    suggestion: str = Field(..., description="The suggested change")
    reasoning: str = Field(..., description="Why this change is suggested")

class ComplexityWarning(BaseModel):
    metric: str = Field(..., description="The name of the metric (e.g., Cyclomatic Complexity)")
    value: float = Field(..., description="The calculated value")
    warning: str = Field(..., description="The warning message")

class ReviewReport(BaseModel):
    summary: str = Field(..., description="Overall summary of the review")
    improvements: List[Improvement] = Field(default_factory=list)
    complexity_warnings: List[ComplexityWarning] = Field(default_factory=list)
    score: int = Field(..., ge=0, le=100, description="Overall code quality score out of 100")

class ReviewResponse(BaseModel):
    filename: str
    report: ReviewReport
