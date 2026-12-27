from fastapi import FastAPI
from app.projects import router

app = FastAPI(title="TeamFlow")

app.include_router(router)

@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}