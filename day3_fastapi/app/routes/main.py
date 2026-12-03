from fastapi import FastAPI, UploadFile, File, HTTPException
from app.services.llm_service import analyze_resume

app = FastAPI()

@app.get("/")
async def home():
    return {
        "message" : "The API is running"
    }

@app.post("/analyze")
async def analyze(file : UploadFile = File(...)):
    pdf_bytes = await file.read()
    if not pdf_bytes:
        raise HTTPException(status_code=400, detail="Failed to read the uploaded file.")

    result = analyze_resume(pdf_bytes)

    if not result:
        raise HTTPException(status_code=400, detail="Failed to analyze the resume.")
    
    return result