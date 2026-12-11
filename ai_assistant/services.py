import requests
import random
from .models import FallbackMessage, AIResponseLog
from django.conf import settings

def get_motivational_message(submission):
    if hasattr(submission, 'ai_feedback'):
        return submission.ai_feedback.message

    score = submission.score
    
    if score >= 80:
        tone = "enthusiastic and praising"
        category = 'high'
    elif score >= 50:
        tone = "encouraging and constructive"
        category = 'medium'
    else:
        tone = "supportive and motivating"
        category = 'low'

    prompt = f"Generate a short motivational message for a student. Score: {score}%. Tone: {tone}. Maximum length: 15 words. Language: Ukrainian."

    try:
        response = requests.post(
            "settings.LM_STUDIO_API_URL,",
            json={
                "model": settings.LM_STUDIO_MODEL,
                "messages": [
                    {"role": "system", "content": "You are a helpful teacher assistant."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7,
                "max_tokens": 50
            },
            timeout=45
        )
        response.raise_for_status()
        message = response.json()['choices'][0]['message']['content'].strip()
        is_fallback = False
        
    except Exception:
        fallbacks = FallbackMessage.objects.filter(score_range=category)
        if fallbacks.exists():
            message = random.choice(fallbacks).text
        else:
            message = "Продовжуй навчання, ти на правильному шляху!"
        is_fallback = True

    AIResponseLog.objects.create(
        submission=submission,
        message=message,
        is_fallback=is_fallback
    )
    
    return message