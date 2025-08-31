import asyncio
from pydantic import BaseModel
from src.httpx_apiclient.apiclient import ApiClient
from httpx import Response
from typing import Type, TypeVar, List

# ==========================
# Typed response example
# ==========================
T = TypeVar("T")

class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str


client = ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2)


def sync_crud_example():
    # =======================
    # Sync CRUD using parse_response
    # =======================

    # Create
    post_resp: Response = client.post("/posts", json={"title": "Hello", "body": "World", "userId": 1})
    post_obj: Post = client.parse_response(post_resp, Post)
    print("Created Post:", post_obj)

    # Read (list)
    posts_resp: Response = client.get("/posts", params={"userId": 1})
    posts_list: List[Post] = [client.parse_response(Response(200, json=p), Post) for p in posts_resp.json()]
    print("Fetched Posts:", posts_list)

    # Update
    updated_resp: Response = client.patch("/posts/1", json={"title": "Updated"})
    updated_post: Post = client.parse_response(updated_resp, Post)
    print("Updated Post:", updated_post)

    # Delete
    del_resp: Response = client.delete("/posts/1")
    print("Delete Status:", del_resp.status_code)


# ==========================
# Async CRUD example
# ==========================
async def async_crud_example():
    async_client = ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2)

    # Create
    post_resp = await async_client.async_post("/posts", json={"title": "Hello", "body": "World", "userId": 1})
    post_obj = async_client.parse_response(post_resp, Post)
    print("Async Created Post:", post_obj)

    # Read
    post_resp = await async_client.async_get("/posts/1")
    post_obj = async_client.parse_response(post_resp, Post)
    print("Async Fetched Post:", post_obj)

    # Update
    updated_resp = await async_client.async_patch("/posts/1", json={"title": "Updated"})
    updated_post = async_client.parse_response(updated_resp, Post)
    print("Async Updated Post:", updated_post)

    # Delete
    del_resp = await async_client.async_delete("/posts/1")
    print("Async Delete Status:", del_resp.status_code)


if __name__ == '__main__':
    sync_crud_example()
    asyncio.run(async_crud_example())
