from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.auth import router as auth_router
from app.api.events import router as event_router
from app.api.dashboard import router as dashboard_router


app = FastAPI(
    title="College Events API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(event_router)
app.include_router(dashboard_router)

@app.get("/")
def root():
    return {
        "message": "College Events API Running"
    }