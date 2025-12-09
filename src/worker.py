from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from workers import WorkerEntrypoint

from routers.iwazaki_router import iwazakiRouter
from routers.nakamura_router import nakamuraRouter
from routers.isii_router import isiiRouter
from routers.kaneko_router import kanekoRouter
from routers.soga_router import sogaRouter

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

app.include_router(iwazakiRouter)
app.include_router(isiiRouter)
app.include_router(nakamuraRouter)
app.include_router(kanekoRouter)
app.include_router(sogaRouter)

@app.get("/hello")
async def hello():
    return { "message": "hello world!" }

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        import asgi

        return await asgi.fetch(app, request.js_object, self.env)
