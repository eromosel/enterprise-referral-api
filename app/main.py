from fastapi import FastAPI

app = FastAPI(title="Enterprise Referral API")


@app.get("/health")
def health_check():
    return {"status": "healthy"}
