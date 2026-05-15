from app.services.ai_service import ai_service
from app.api.webhooks import whatsapp_webhook, telegram_webhook

def run_tests():
    print("Running AI Pipeline Tests...")
    
    # 1. Test FAKE response
    res1 = ai_service.check_text_claim("Drinking hot water cures COVID")
    assert res1['classification'] == 'FAKE', f"Expected FAKE, got {res1}"
    print("✅ FAKE claim correctly identified.")
    
    # 2. Test MISLEADING response
    res2 = ai_service.check_text_claim("Bank is asking for a new OTP")
    assert res2['classification'] == 'MISLEADING', f"Expected MISLEADING, got {res2}"
    print("✅ MISLEADING claim correctly identified.")
    
    # 3. Test NEEDS MORE EVIDENCE response
    res3 = ai_service.check_text_claim("The Prime Minister visited the new bridge today.")
    assert res3['classification'] == 'NEEDS MORE EVIDENCE', f"Expected NEEDS MORE EVIDENCE, got {res3}"
    print("✅ NEEDS MORE EVIDENCE correctly identified.")
    
    # 4. Test Webhooks
    print("\nRunning Webhook Tests...")
    wh_res1 = whatsapp_webhook({"message": "Does hot water cure Covid?"})
    assert wh_res1['reply_sent']['classification'] == 'FAKE'
    print("✅ WhatsApp Webhook successfully processed FAKE claim.")
    
    wh_res2 = telegram_webhook({"message": {"text": "Bank OTP scam going around"}})
    assert wh_res2['reply_sent']['classification'] == 'MISLEADING'
    print("✅ Telegram Webhook successfully processed MISLEADING claim.")
    
    print("\nAll Core Pipeline and Webhook tests PASSED! 🚀")

if __name__ == "__main__":
    run_tests()
