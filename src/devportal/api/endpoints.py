from typing import Annotated

from fastapi import APIRouter, Depends

from devportal.core.sandbox import SandboxEngine
from devportal.models.schemas import ApiKeyResponse, SandboxProvisionRequest, SandboxProvisionResponse

router = APIRouter()

def get_engine() -> SandboxEngine:
    return SandboxEngine()

@router.post("/keys/generate", response_model=ApiKeyResponse)
async def generate_key(developer_id: str, engine: Annotated[SandboxEngine, Depends(get_engine)]) -> ApiKeyResponse:
    key = await engine.generate_api_key(developer_id)
    return ApiKeyResponse(
        developer_id=developer_id,
        api_key=key,
        message="Use this key to authenticate your local mock agents."
    )

@router.post("/sandbox/provision", response_model=SandboxProvisionResponse)
async def provision_sandbox(
    req: SandboxProvisionRequest, 
    engine: Annotated[SandboxEngine, Depends(get_engine)]
) -> SandboxProvisionResponse:
    sandbox_id, mock_svid = await engine.provision_sandbox(
        developer_id=req.developer_id,
        agent_id=req.mock_agent_id,
        role=req.mock_role,
        score=req.mock_trust_score
    )
    return SandboxProvisionResponse(
        sandbox_id=sandbox_id,
        mock_svid=mock_svid,
        message="Local sandbox environment successfully provisioned."
    )
