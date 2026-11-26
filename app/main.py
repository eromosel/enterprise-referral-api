from fastapi import FastAPI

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
