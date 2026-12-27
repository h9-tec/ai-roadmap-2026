"""Simple provider interface. Network use requires explicit configuration."""
import asyncio
import os
import httpx


async def chat(prompt: str, *, endpoint: str | None = None, key="", model="local-model", max_attempts=3, transport=None) -> tuple[str, int | None]:
    endpoint = endpoint or os.getenv("MODEL_ENDPOINT")
    if not endpoint:
        return "Offline mock response (no model called).", None
    # Endpoint is operator configuration, never user-supplied.
    if not 1 <= max_attempts <= 5:
        raise ValueError("max_attempts must be between 1 and 5")
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    async with httpx.AsyncClient(timeout=10.0, transport=transport, headers=headers, follow_redirects=False) as client:
        for attempt in range(max_attempts):
            try:
                response = await client.post(endpoint.rstrip("/") + "/chat/completions", json={"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": 128, "temperature": 0})
                response.raise_for_status()
                body = response.json()
                content = body["choices"][0]["message"]["content"]
                if not isinstance(content, str):
                    raise ValueError("invalid provider response")
                total = body.get("usage", {}).get("total_tokens")
                return content, total if isinstance(total, int) and total >= 0 else None
            except httpx.HTTPStatusError as e:
                if e.response.status_code not in {408, 429, 500, 502, 503, 504} or attempt == max_attempts - 1:
                    raise
            except httpx.TransportError:
                if attempt == max_attempts - 1:
                    raise
            await asyncio.sleep(.1 * 2**attempt)
    raise RuntimeError("retry loop exhausted")
