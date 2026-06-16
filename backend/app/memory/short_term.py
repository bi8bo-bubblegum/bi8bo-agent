import json
import redis.asyncio as aioredis

class ShortTermMemory:
    def __init__(self, redis_url: str = "redis://36.151.146.198:6379/1"):
        self._redis = aioredis.from_url(redis_url, decode_responses=True)

    async def save_context(self, key: str, data: dict, ttl: int = 3600) -> None:
        await self._redis.setex(key, ttl, json.dumps(data, ensure_ascii=False))

    async def get_context(self, key: str) -> dict | None:
        val = await self._redis.get(key)
        return json.loads(val) if val else None

    async def save_state(self, key: str, data: dict, ttl: int = 7200) -> None:
        state_key = f"{key}:state"
        await self._redis.setex(state_key, ttl, json.dumps(data, ensure_ascii=False))

    async def get_state(self, key: str) -> dict | None:
        state_key = f"{key}:state"
        val = await self._redis.get(state_key)
        return json.loads(val) if val else None

    async def delete(self, key: str) -> None:
        await self._redis.delete(key, f"{key}:state")

    async def close(self) -> None:
        await self._redis.close()