import asyncio
from typing import List, TypeVar
from pydantic import BaseModel
from src.httpx_apiclient.apiclient import ApiClient

T = TypeVar("T", bound=BaseModel)


# ==========================
# Model
# ==========================
class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str


# ==========================
# Sync CRUD Handler
# ==========================
from typing import List


class SyncPostClient:
    def __init__(self, client: ApiClient):
        """
        SyncPostClient does not manage ApiClient lifecycle.
        The client must already be initialized and ready.
        """
        self.client = client

    def create_post(self, post_data: dict) -> Post:
        return self.client.post("/posts", json=post_data, model=Post)

    def get_post(self, post_id: int) -> Post:
        return self.client.get(f"/posts/{post_id}", model=Post)

    def list_posts(self, user_id: int = None) -> List[Post]:
        params = {"userId": user_id} if user_id else None
        return self.client.get("/posts", params=params, model=Post)

    def update_post(self, post_id: int, update_data: dict) -> Post:
        return self.client.patch(f"/posts/{post_id}", json=update_data, model=Post)

    def delete_post(self, post_id: int):
        return self.client.delete(f"/posts/{post_id}")


# ==========================
# Async CRUD Handler
# ==========================
class AsyncPostClient:
    def __init__(self, client: ApiClient):
        """
        AsyncPostClient does not manage ApiClient lifecycle.
        The client must already be initialized and async-ready.
        """
        self.client = client

    async def create_post(self, post_data: dict) -> Post:
        return await self.client.async_post("/posts", json=post_data, model=Post)

    async def get_post(self, post_id: int) -> Post:
        return await self.client.async_get(f"/posts/{post_id}", model=Post)

    async def update_post(self, post_id: int, update_data: dict) -> Post:
        return await self.client.async_patch(f"/posts/{post_id}", json=update_data, model=Post)

    async def delete_post(self, post_id: int):
        return await self.client.async_delete(f"/posts/{post_id}")


# ==========================
# Usage Example
# ==========================
def run_sync_example():
    with ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2) as client:
        post_service = SyncPostClient(client)
        post_id = 1

        created = post_service.create_post({"title": "Hello", "body": "World", "userId": 1})
        print("Created:", created)

        fetched = post_service.get_post(post_id)
        print("Fetched:", fetched)

        updated = post_service.update_post(post_id, {"title": "Updated"})
        print("Updated:", updated)

        post_service.delete_post(post_id)
        print("Deleted")


async def run_async_example():
    async with ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2) as client:
        post_service = AsyncPostClient(client)
        post_id = 1

        created = await post_service.create_post({"title": "Hello", "body": "World", "userId": 1})
        print("Async Created:", created)

        fetched = await post_service.get_post(post_id)
        print("Async Fetched:", fetched)

        updated = await post_service.update_post(post_id, {"title": "Updated"})
        print("Async Updated:", updated)

        await post_service.delete_post(post_id)
        print("Async Deleted")


if __name__ == "__main__":
    print("=== Running Sync Example ===")
    run_sync_example()

    print("\n=== Running Async Example ===")
    asyncio.run(run_async_example())
