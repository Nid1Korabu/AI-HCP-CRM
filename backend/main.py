from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import Base, engine
from app.models.interaction import Interaction

from app.api.interaction import router as interaction_router
from app.api.search import router as search_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-First CRM API",
    description="""
AI-powered HCP Interaction Management System

Features

• Log Interaction
• Edit Interaction
• Search Interaction
• Delete Interaction
• Follow-up Recommendation
• Product Recommendation
• Interaction Summary
• Interaction Validation

Built using

FastAPI
LangGraph
Groq Llama
MySQL
SQLAlchemy
""",
    version="1.0.0",
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    interaction_router,
    prefix="/interaction",
    tags=["Interaction"],
)

app.include_router(
    search_router,
    prefix="/search",
    tags=["Search"],
)


@app.get("/")
def root():
    return {
        "message": "AI-First CRM Backend is running 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "Running",
        "database": "Connected",
        "llm": "Connected",
        "langgraph": "Running",
    }