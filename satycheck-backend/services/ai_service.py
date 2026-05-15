import time
import re
from typing import Dict, Any

try:
    from PIL import Image
    import pytesseract
    
    # Tell Python where Tesseract is installed
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

except ImportError:
    pass

class AIService:
    def __init__(self):
        # Scam categories and weights based on high-risk indicators
        self.scam_rules = [
            {
                "flag": "Lottery scam",
                "keywords": ["lottery", "prize", "congratulations", "won", "reward", "lucky draw"],
                "weight": 50,
                "issue": "Fake prize or lottery claim detected."
            },
            {
                "flag": "Request for OTP/Password",
                "keywords": ["otp", "password", "cvv", "pin", "card number", "banking details", "credit card"],
                "weight": 60,
                "issue": "Request for OTP, password, or banking details."
            },
            {
                "flag": "Bank impersonation / Fake KYC",
                "keywords": ["kyc", "account suspension", "account blocked", "bank account", "verify your account", "pan card", "aadhaar", "sbi", "hdfc", "icici", "rbi"],
                "weight": 50,
                "issue": "Possible impersonation of a bank or government agency (e.g., Fake KYC)."
            },
            {
                "flag": "Urgency language",
                "keywords": ["urgent", "immediately", "act now", "claim now", "action required", "before it's too late", "today only"],
                "weight": 20,
                "issue": "Psychological pressure or urgency language."
            },
            {
                "flag": "Payment/UPI request",
                "keywords": ["payment request", "upi request", "pay immediately", "send money", "scan this qr", "gpay", "phonepe", "paytm", "refund"],
                "weight": 40,
                "issue": "Urgent payment or UPI request."
            },
            {
                "flag": "Parcel delivery scam",
                "keywords": ["parcel delivery", "package pending", "customs fee", "delivery failed", "update delivery", "india post package"],
                "weight": 40,
                "issue": "Fake parcel delivery notification."
            },
            {
                "flag": "Job offer scam",
                "keywords": ["job offer", "work from home", "part time job", "earn money daily", "youtube like", "telegram job", "salary"],
                "weight": 40,
                "issue": "Suspicious unsolicited job offer."
            },
            {
                "flag": "Crypto/Investment scam",
                "keywords": ["crypto", "bitcoin", "investment", "double your money", "high returns", "trade now"],
                "weight": 40,
                "issue": "Suspicious crypto or investment scheme."
            }
        ]
        self.shortened_domains = ["bit.ly", "t.co", "tinyurl.com", "goo.gl", "ow.ly", "is.gd", "buff.ly", "rb.gy", "cutt.ly"]
        self.marketing_keywords = ["discount", "offer", "sale", "% off", "buy now", "subscribe", "limited time", "cashback", "promo"]
        self.automated_keywords = ["your order", "shipped", "delivered", "appointment", "reminder", "verification code is", "login attempt"]

    def extract_text_from_image(self, image_bytes: bytes) -> str:
        """
        Extract text from an image byte array using OCR.
        """
        import io
        try:
            image = Image.open(io.BytesIO(image_bytes))
            text = pytesseract.image_to_string(image)
            return text.strip()
        except Exception as e:
            print(f"OCR Error: {e}")
            return ""

    def check_text_claim(self, text: str) -> Dict[str, Any]:
        """
        Analyze text for scam patterns, URLs, and categorize risk.
        """
        # Mock delay for "processing"
        time.sleep(1)
        
        if not text.strip():
            return {
                "category": "Unknown",
                "risk_score": 0,
                "sender_type": "Unknown",
                "detected_issues": ["No readable text found."],
                "advice": "We could not fully analyze the message. Please resend the message text or upload a clearer screenshot.",
                "flags": []
            }

        text_lower = text.lower()
        score = 0
        detected_issues = []
        flags = []
        
        # 1. Check for suspicious shortened links
        has_short_link = False
        for domain in self.shortened_domains:
            if domain in text_lower:
                if not has_short_link:
                    score += 30
                    has_short_link = True
                    flags.append("Shortened link")
                detected_issues.append(f"Suspicious shortened link detected: {domain}")

        # Basic non-secure link check
        urls = re.findall(r'(https?://[^\s]+)', text)
        if urls:
            for url in urls:
                if "http://" in url and "http://" in text_lower:
                    if "Non-secure HTTP" not in flags:
                        score += 5
                        flags.append("Non-secure HTTP")
                        detected_issues.append("Non-secure HTTP link detected.")
        
        # 2. Check for scam keywords using heuristic rules
        for rule in self.scam_rules:
            if any(word in text_lower for word in rule["keywords"]):
                score += rule["weight"]
                if rule["flag"] not in flags:
                    flags.append(rule["flag"])
                    detected_issues.append(rule["issue"])

        # 3. Check for Marketing or Automated logic
        found_marketing = any(word in text_lower for word in self.marketing_keywords)
        found_automated = any(word in text_lower for word in self.automated_keywords)
        
        # Cap score at 100
        risk_score = min(score, 100)

        # 4. Determine Sender Type and Category based on Score
        sender_type = "Real Person"
        category = "Safe"
        advice = "This message appears safe, but always remain cautious with unknown senders."

        if risk_score >= 85:
            category = "Scam"
            sender_type = "Scammer"
            advice = "Do NOT click the link and do not share personal information. Block the sender."
        elif risk_score >= 50:
            category = "Suspicious"
            sender_type = "Scammer"
            advice = "Be very careful. Verify the sender's identity before interacting."
            if not detected_issues:
                detected_issues.append("Message pattern looks unusual.")
        elif risk_score > 0:
            if found_marketing:
                category = "Promotional"
                sender_type = "Marketing"
                advice = "This looks like a promotional message with some risk indicators."
            else:
                category = "Suspicious"
                sender_type = "Real Person"
                advice = "This message has some suspicious elements. Please verify."
        else:
            if found_marketing:
                category = "Promotional"
                sender_type = "Marketing"
                advice = "This appears to be standard marketing."
            elif found_automated:
                category = "Safe"
                sender_type = "Service"
                advice = "This appears to be a standard automated notification."

        if not detected_issues and risk_score == 0:
            detected_issues.append("No obvious issues detected.")

        return {
            "category": category,
            "risk_score": risk_score,
            "sender_type": sender_type,
            "detected_issues": detected_issues,
            "advice": advice,
            "flags": flags
        }

ai_service = AIService()
