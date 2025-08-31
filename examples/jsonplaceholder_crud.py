import asyncio
from pydantic import BaseModel
from src.httpx_apiclient.apiclient import ApiClient
from typing import List


class Post(BaseModel):
    userId: int
    id: int
    title: str
    body: str


# ==========================
# Sync CRUD example
# ==========================
def sync_crud_example():
    with ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2, debug=True) as client:
        # Create
        post_obj: Post = client.post(
            "/posts",
            json={"title": "Hello", "body": "World", "userId": 1},
            model=Post
        )
        print("Created Post:", post_obj)

        # Read (list)
        posts_list: List[Post] = client.get("/posts", params={"userId": 1}, model=Post)
        print("Fetched Posts:", posts_list)

        # Update
        updated_post: Post = client.patch(
            "/posts/1",
            json={"title": "Updated"},
            model=Post
        )
        print("Updated Post:", updated_post)

        # Delete
        del_resp = client.delete("/posts/1")
        print("Delete Status:", del_resp.status_code)


# ==========================
# Async CRUD example
# ==========================
async def async_crud_example():
    async with ApiClient("https://jsonplaceholder.typicode.com", transport_level_retries=2) as client:
        # Create
        post_obj: Post = await client.async_post(
            "/posts",
            json={"title": "Hello", "body": "World", "userId": 1},
            model=Post
        )
        print("Async Created Post:", post_obj)

        # Read
        post_obj: Post = await client.async_get(
            "/posts/1",
            model=Post
        )
        print("Async Fetched Post:", post_obj)

        # Update
        updated_post: Post = await client.async_patch(
            "/posts/1",
            json={"title": "Updated"},
            model=Post
        )
        print("Async Updated Post:", updated_post)

        # Delete
        del_resp = await client.async_delete("/posts/1")
        print("Async Delete Status:", del_resp.status_code)


if __name__ == '__main__':
    sync_crud_example()
    asyncio.run(async_crud_example())
