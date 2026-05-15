from fastapi import APIRouter
from app.services.ai_service import ai_service

webhook_router = APIRouter()

@webhook_router.post("/whatsapp")
def whatsapp_webhook(payload: dict):
    # This would parse the Meta Graph API payload
    # For now, simulate receiving a text message:
    message = payload.get("message", "Test covid hot water")
    result = ai_service.check_text_claim(message)
    
    # Format the reply exactly as specified for WhatsApp
    reply_text = f"*{result['category']}* \\n"
    reply_text += f"Risk Score: {result['risk_score']}%\\n"
    reply_text += f"Sender Type: {result['sender_type']}\\n\\n"
    
    if result.get("detected_issues"):
        reply_text += "*Detected Issues:*\\n"
        for issue in result["detected_issues"]:
            reply_text += f"• {issue}\\n"
        reply_text += "\\n"
        
    reply_text += f"*Advice:*\\n{result['advice']}"
    
    if result["risk_score"] > 85:
        reply_text = "🚨 *SCAM ALERT* 🚨\\n\\n" + reply_text
    
    # Normally this would trigger a POST back to the WhatsApp API
    return {"status": "success", "reply_sent": reply_text}

@webhook_router.post("/telegram")
def telegram_webhook(payload: dict):
    message = payload.get("message", {}).get("text", "Test bank otp")
    result = ai_service.check_text_claim(message)
    
    return {"status": "success", "reply_sent": result}
