from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse
# ✅ FIX 1: Import the new function name
from app.services.boltic_client import call_boltic_webhook
# ✅ FIX 2: Import settings to get the URL
from app.core.config import settings

router = APIRouter()

def slack_response(text:str, response_type:str="in_channel"):
    return JSONResponse(
        {
            "response_type": response_type,
            "text": text
        }
    )

@router.post("/summary")
async def summary(request: Request):
    """
    Receives a request from Slack (or Curl), sends it to the Boltic Webhook,
    and returns the AI summary.
    """
    form = await request.form()
    # Default text if none provided
    user_text = form.get("text", "Summarize this request").strip()
    
    # ✅ FIX 3: Get the URL from settings
    webhook_url = settings.BOLTIC_WEBHOOK_URL

    if not webhook_url:
        return slack_response("⚠️ Error: BOLTIC_WEBHOOK_URL is missing in .env or config.py")

    # ✅ FIX 4: Call the new function
    result = await call_boltic_webhook(
        webhook_url,
        {"userPrompt": user_text}
    )

    # Boltic usually returns the full JSON. We want the "text" field from the response node.
    final_text = result.get("text", "⚠️ Boltic AI finished, but returned no text.")
    
    return slack_response(final_text)