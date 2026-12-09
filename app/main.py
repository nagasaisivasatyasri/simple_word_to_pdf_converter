from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.converter import convert_word_to_pdf
from app.word_reader import read_word_document
from app.ai_agent import analyze_document
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request

import os
import shutil



app = FastAPI(title="Word to PDF AI Agent")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "converted"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Welcome to Word to PDF AI Agent"}


@app.post("/convert")
async def convert_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".docx"):
        raise HTTPException(
            status_code=400,
            detail="Only DOCX files are supported"
        )

    input_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Read Word document
        document_text = read_word_document(input_path)

        # Analyze document
        analysis = analyze_document(document_text)

        # Convert Word to PDF
        pdf_path = convert_word_to_pdf(
            input_path,
            OUTPUT_FOLDER
        )

        return {
            "message": "Conversion successful",
            "analysis": analysis,
            "download_url": f"/download/{os.path.basename(pdf_path)}"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/ui")
def frontend(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={"request": request}

    )
@app.get("/download/{filename}")
def download_pdf(filename: str):

    pdf_path = os.path.join(OUTPUT_FOLDER, filename)

    if not os.path.isfile(pdf_path):
        raise HTTPException(
            status_code=404,
            detail="PDF file not found"
        )

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=filename
    )
