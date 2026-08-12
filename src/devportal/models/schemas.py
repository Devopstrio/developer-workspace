from pydantic import BaseModel


class ApiKeyResponse(BaseModel):
    developer_id: str
    api_key: str
    message: str

class SandboxProvisionRequest(BaseModel):
    developer_id: str
    mock_agent_id: str
    mock_role: str
    mock_trust_score: int

class SandboxProvisionResponse(BaseModel):
    sandbox_id: str
    mock_svid: str
    message: str
