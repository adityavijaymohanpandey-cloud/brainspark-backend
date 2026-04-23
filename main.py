from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine
from routers import auth, user, games, ai
from seed.seed_data import seed_db

# Create tables
models.Base.metadata.create_all(bind=engine)

# Seed database on startup (sync)
seed_db()

app = FastAPI(title="BrainSpark Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(user.router, prefix="/api/user", tags=["User"])
app.include_router(games.router, prefix="/api/games", tags=["Games"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI Features"])

@app.get("/")
def read_root():
    return {"message": "Welcome to BrainSpark API! Visit /docs for documentation."}
