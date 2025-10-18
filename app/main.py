from fastapi import FastAPI, HTTPException
import httpx, os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="JSONPlaceholder Agent")
BASE_URL = os.getenv("JSONPLACEHOLDER_BASE_URL")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users")
async def list_users():
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/users")
    return r.json()

@app.get("/posts")
async def list_posts(user_id: int = None):
    params = {"userId": user_id} if user_id else {}
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/posts", params=params)
    return r.json()

@app.get("/todos")
async def list_todos(user_id: int = None):
    params = {"userId": user_id} if user_id else {}
    async with httpx.AsyncClient() as client:
        r = await client.get(f"{BASE_URL}/todos", params=params)
    return r.json()
