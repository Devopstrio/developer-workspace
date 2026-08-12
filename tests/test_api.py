from typing import Any
from unittest.mock import AsyncMock, patch

import pytest
from fastapi.testclient import TestClient

from devportal.main import app

client = TestClient(app)

def test_health_check() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "developer_sandbox"

@pytest.mark.asyncio
@patch("devportal.api.endpoints.SandboxEngine")
async def test_generate_key(mock_engine_class: Any) -> None:
    mock_instance = mock_engine_class.return_value
    mock_instance.generate_api_key = AsyncMock(return_value="dev_12345")
    
    app.dependency_overrides[mock_engine_class] = lambda: mock_instance
    
    response = client.post("/v1/dev/keys/generate?developer_id=dev-99")
    assert response.status_code == 200
    data = response.json()
    assert data["api_key"] == "dev_12345"

@pytest.mark.asyncio
@patch("devportal.api.endpoints.SandboxEngine")
async def test_provision_sandbox(mock_engine_class: Any) -> None:
    mock_instance = mock_engine_class.return_value
    mock_instance.provision_sandbox = AsyncMock(return_value=("sbx_abc", "spiffe://sandbox/test"))
    
    app.dependency_overrides[mock_engine_class] = lambda: mock_instance
    
    response = client.post("/v1/dev/sandbox/provision", json={
        "developer_id": "dev-99",
        "mock_agent_id": "test-agent",
        "mock_role": "admin",
        "mock_trust_score": 100
    })
    assert response.status_code == 200
    data = response.json()
    assert data["sandbox_id"] == "sbx_abc"
