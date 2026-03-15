from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from src.reviewer import review_code
from src.models import ReviewResponse

app = FastAPI(title="AI Code Reviewer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/review", response_model=ReviewResponse)
async def create_review(file: UploadFile = File(...)):
    if not file.filename.endswith(('.py', '.js')):
        raise HTTPException(status_code=400, detail="Only .py and .js files are supported")
    
    content = await file.read()
    code_str = content.decode("utf-8")
    
    try:
        report = await review_code(code_str, file.filename)
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
