import httpx
import os
from typing import Dict, Any

class AlphasClient:
    """HTTP client for communicating with the bot_alphas service."""

    def __init__(self):
        self.alphas_url = os.getenv("ALPHAS_URL", "http://bot_alphas:8080")

    async def get_health(self) -> Dict[str, Any]:
        """
        Get health status from bot_alphas service.
        Returns health check response or raises exception on failure.
        """
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(f"{self.alphas_url}/health", timeout=5.0)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError as e:
                raise Exception(f"Failed to connect to alphas service: {str(e)}")
