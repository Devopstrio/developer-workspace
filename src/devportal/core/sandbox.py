import secrets

import aiosqlite
import structlog

logger = structlog.get_logger()

class SandboxEngine:
    def __init__(self, db_path: str = "sandbox.db"):
        self.db_path = db_path

    async def _init_db(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS api_keys (
                    developer_id TEXT PRIMARY KEY,
                    api_key TEXT NOT NULL
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS sandbox_agents (
                    sandbox_id TEXT PRIMARY KEY,
                    developer_id TEXT,
                    agent_id TEXT,
                    role TEXT,
                    trust_score INTEGER
                )
            """)
            await db.commit()

    async def generate_api_key(self, developer_id: str) -> str:
        await self._init_db()
        # Generate a secure 32-byte hex key for the developer
        new_key = f"dev_{secrets.token_hex(32)}"
        
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "INSERT OR REPLACE INTO api_keys (developer_id, api_key) VALUES (?, ?)",
                (developer_id, new_key)
            )
            await db.commit()
            
        logger.info("Generated new API Key", developer_id=developer_id)
        return new_key

    async def provision_sandbox(self, developer_id: str, agent_id: str, role: str, score: int) -> tuple[str, str]:
        await self._init_db()
        sandbox_id = f"sbx_{secrets.token_hex(8)}"
        mock_svid = f"spiffe://sandbox.local/agent/{agent_id}"
        
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                """
                INSERT INTO sandbox_agents (sandbox_id, developer_id, agent_id, role, trust_score)
                VALUES (?, ?, ?, ?, ?)
                """,
                (sandbox_id, developer_id, agent_id, role, score)
            )
            await db.commit()
            
        logger.info("Provisioned Mock Sandbox", sandbox_id=sandbox_id, agent=agent_id)
        return sandbox_id, mock_svid
