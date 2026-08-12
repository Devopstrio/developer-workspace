import structlog
import uvicorn
from fastapi import FastAPI

from devportal.api.endpoints import router as devportal_router

logger = structlog.get_logger()

app = FastAPI(
    title="Developer Workspace Portal",
    description="Local Sandbox and API Key Provisioning for Developers building AI Agents.",
    version="1.0.0"
)

app.include_router(devportal_router, prefix="/v1/dev", tags=["Developer Tools"])

@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "healthy", "mode": "developer_sandbox"}

def start() -> None:
    logger.info("Starting Developer Workspace Portal on 0.0.0.0:8000")
    uvicorn.run("devportal.main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    start()
