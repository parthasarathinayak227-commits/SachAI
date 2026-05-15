from fastapi import APIRouter, File, UploadFile
from pydantic import BaseModel
from services.ai_service import ai_service

api_router = APIRouter()

class TextClaim(BaseModel):
    text: str

@api_router.post("/analyze/text")
def analyze_text(claim: TextClaim):
    result = ai_service.check_text_claim(claim.text)
    return result

@api_router.post("/analyze/image")
async def analyze_image(file: UploadFile = File(...)):
    image_bytes = await file.read()
    
    # 1. Extract text using OCR
    extracted_text = ai_service.extract_text_from_image(image_bytes)
    
    # 2. Validate empty extraction
    if not extracted_text.strip():
        return {
            "category": "Unknown",
            "risk_score": 0,
            "sender_type": "Unknown",
            "detected_issues": ["Could not read any text from the screenshot."],
            "advice": "Please upload a clearer screenshot with visible text."
        }
        
    # 3. Process the extracted text using the same AI logic
    result = ai_service.check_text_claim(extracted_text)
    
    # Optionally append clarification that this was read from an image
    result["extracted_text"] = extracted_text
    
    return result
