from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="AgentAI Senior Portfolio",
    description="Tanmay's 4-month journey to Senior AgentAI Backend Developer",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "AgentAI backend foundation is up! (Java Spring Boot style)",
        "date": "2026-03-30"
    }

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)