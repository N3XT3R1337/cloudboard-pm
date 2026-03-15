from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import create_tables
from app.routers import auth, users, teams, projects, boards, sprints, epics, issues, comments, attachments, time_entries, labels, analytics, search, websocket


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(
    title="CloudBoard PM",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(teams.router)
app.include_router(projects.router)
app.include_router(boards.router)
app.include_router(sprints.router)
app.include_router(epics.router)
app.include_router(issues.router)
app.include_router(comments.router)
app.include_router(attachments.router)
app.include_router(time_entries.router)
app.include_router(labels.router)
app.include_router(analytics.router)
app.include_router(search.router)
app.include_router(websocket.router)


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "CloudBoard PM"}
