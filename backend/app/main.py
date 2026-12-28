from fastapi import FastAPI

app = FastAPI(
    title="Portfolio API",
    description="API for the portfolio and case study platform.",
    version="0.1.0",
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
