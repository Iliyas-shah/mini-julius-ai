import httpx
from app.core.config import settings

async def call_boltic_webhook(webhook_url: str, payload: dict) -> dict:
    """
    Directly triggers a Boltic Webhook URL.
    """
    if not webhook_url:
        return {"text": "[DEV] No Webhook URL provided. Check .env"}

    headers = {
        "Content-Type": "application/json",
        # Note: Webhooks often don't need the Bearer token if they are public triggers, 
        # but sending it doesn't hurt if your settings have it.
    }
    
    # Wrap payload in the structure Boltic expects
    # (Your test showed it expects {"payload": ...})
    final_body = {"payload": payload}

    async with httpx.AsyncClient(timeout=30) as client:
        try:
            resp = await client.post(webhook_url, json=final_body, headers=headers)
            resp.raise_for_status()
            
            # Boltic Webhooks usually return the JSON response from the last node
            return resp.json()
        except Exception as e:
            print(f"Error calling Boltic Webhook: {e}")
            return {"text": "⚠️ Error connecting to Boltic AI."}