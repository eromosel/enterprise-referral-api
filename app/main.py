import os

from fastapi import FastAPI

APP_ENV = os.getenv("APP_ENV", "development")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

app = FastAPI(title="Enterprise Referral API")


@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "System operational -Engineer B"}


@app.get("/referrals")
def get_referrals():
    return [
        {
            "id": 1,
            "name": "John Smith",
            "status": "pending",
        },
        {
            "id": 2,
            "name": "Mary Johnson",
            "status": "approved",
        },
    ]
