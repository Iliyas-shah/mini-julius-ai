import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_ENV: str = os.getenv("APP_ENV", "dev")
    PORT: int = int(os.getenv("PORT", 8000))

    # Keep your existing ones
    BOLTIC_BASE_URL: str = os.getenv("BOLTIC_BASE_URL", "").rstrip("/")
    BOLTIC_API_KEY: str = os.getenv("BOLTIC_API_KEY", "")
    
    # ✅ ADD THIS LINE to match your .env variable
    BOLTIC_WEBHOOK_URL: str = os.getenv("BOLTIC_WEBHOOK_URL", "")

settings = Settings()