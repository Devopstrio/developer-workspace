<div align="center">
  <img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" alt="Devopstrio Logo" height="60">
</div>

<h1 align="center">Developer Workspace Portal</h1>

<p align="center">
  <strong>Local Sandbox Environment and API Key Provisioning for Autonomous AI Agent Developers</strong>
</p>

---

## 1. Executive Summary

While administrators use the `enterprise-ai-workspace` to manage production workloads, software engineers need a safe, isolated environment to build and test their agents.

The **Developer Workspace Portal** is a lightweight, local-first backend that allows developers to spin up "Sandbox" environments. It provisions mock SPIFFE identities and spoofed trust scores using an embedded `aiosqlite` database, meaning developers can run full integration tests on their laptops without spinning up heavy cloud infrastructure or Postgres databases.

---

## 2. High-Level Design (HLD)

<div align="center">
  <img src="./docs/assets/developer_workspace_architecture.jpg" alt="Developer Workspace Architecture Diagram" width="600">
  <br/>
  <em>Figure 1: The Developer Workspace Portal generating local mock dependencies.</em>
</div>

### Operational Flow
1. **API Key Generation**: A developer requests a secure, 32-byte hex API key via `POST /v1/dev/keys/generate`. This key is used to authenticate their local CLI scripts to the dev portal.
2. **Sandbox Provisioning**: The developer creates a mock environment via `POST /v1/dev/sandbox/provision`. They can inject dummy `agent_id`, `role`, and `trust_score` values. The portal returns a mock Sandbox ID and a spoofed Workload SVID.
3. **Local Testing**: The developer's agent can now run locally, using the mock SVID to test authorization edge cases (e.g., testing how the agent behaves if its trust score drops to 20).

---

## 3. Low-Level Design (LLD)

### 3.1 Tech Stack
* **Framework**: FastAPI (Python 3.12)
* **Storage**: Embedded SQLite (via `aiosqlite`)
* **Security**: `secrets.token_hex` for cryptographically sound key generation.

### 3.2 Folder Architecture

```mermaid
graph TD
    A[developer-workspace] --> B(.github/)
    A --> C(docs/)
    A --> D(src/devportal/)
    A --> E(tests/)
    A --> F[pyproject.toml]
    D --> G(api/)
    D --> H(core/)
    D --> I(models/)
    H --> J[sandbox.py]
    G --> K[endpoints.py]
    I --> L[schemas.py]
```

---

## 4. API Specification

### 4.1 Generate Developer API Key
```bash
curl -X POST "http://localhost:8000/v1/dev/keys/generate?developer_id=eng-john"
```
**Response**:
```json
{
  "developer_id": "eng-john",
  "api_key": "dev_3f8a9b...",
  "message": "Use this key to authenticate your local mock agents."
}
```

### 4.2 Provision Sandbox Environment
```bash
curl -X POST http://localhost:8000/v1/dev/sandbox/provision \
  -H "Content-Type: application/json" \
  -d '{
    "developer_id": "eng-john",
    "mock_agent_id": "test-bot-1",
    "mock_role": "admin",
    "mock_trust_score": 100
  }'
```
**Response**:
```json
{
  "sandbox_id": "sbx_a1b2c3d4",
  "mock_svid": "spiffe://sandbox.local/agent/test-bot-1",
  "message": "Local sandbox environment successfully provisioned."
}
```

---

## 5. Quickstart

Run the Developer Sandbox locally:

```bash
docker-compose up -d --build
```

<hr>
<p align="center">
  <br>
  <i>Empowering engineers to build secure autonomous agents safely.</i>
  <br>
  <b><a href="https://devopstrio.com">© 2026 DevopsTrio Consulting. All rights reserved.</a></b>
</p>
