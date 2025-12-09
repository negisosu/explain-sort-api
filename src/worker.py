from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from workers import WorkerEntrypoint

from services.bubble import bubbleRouter
from services.selection import selectionRouter
from services.insertion import insertionRouter

app = FastAPI()

cors_origins = [
    "http://localhost:5173",
    "https://explain-sort.cloudflare-first.workers.dev"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

app.include_router(bubbleRouter)
app.include_router(selectionRouter)
app.include_router(insertionRouter)

@app.get("/hello")
async def hello():
    return { "message": "hello world!" }

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        import asgi

        return await asgi.fetch(app, request.js_object, self.env)
