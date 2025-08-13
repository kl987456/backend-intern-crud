import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from passlib.hash import bcrypt
from dotenv import load_dotenv

from .database import Base, engine, SessionLocal
from .auth import router as auth_router
from .posts import router as posts_router
from .comments import router as comments_router
from .likes import router as likes_router
from . import models

# Load environment variables from .env
load_dotenv()

# Create DB tables on startup
Base.metadata.create_all(bind=engine)


# ---------- Seed Data ----------
def seed_data():
    db = SessionLocal()
    try:
        if db.query(models.Post).count() == 0:
            demo_username = os.getenv("DEMO_USERNAME", "demo_user")
            demo_password = os.getenv("DEMO_PASSWORD", "demo123")
            hashed_pw = bcrypt.hash(demo_password)

            user = models.User(
                username=demo_username,
                password_hash=hashed_pw
            )

            post1 = models.Post(
                title="First Post",
                content="This is the first sample post.",
                author=user
            )
            post2 = models.Post(
                title="Second Post",
                content="Another exciting blog post!",
                author=user
            )

            db.add(user)
            db.add_all([post1, post2])
            db.commit()
            print("✅ Seed data added!")
        else:
            print("ℹ️ Database already has data, skipping seed.")
    finally:
        db.close()


# ---------- FastAPI App ----------
app = FastAPI(
    title=os.getenv("APP_NAME", "LawVriksh Blog API"),
    version=os.getenv("APP_VERSION", "1.0.0")
)


# Run seed data on startup
@app.on_event("startup")
def on_startup():
    seed_data()


# ---------- CORS Middleware ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ALLOW_ORIGINS", "*").split(","),
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)


# ---------- Routers ----------
app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
app.include_router(posts_router, prefix="/api/posts", tags=["Posts"])
app.include_router(comments_router, prefix="/api/posts", tags=["Comments"])
app.include_router(likes_router, prefix="/api/posts", tags=["Likes"])


# ---------- Routes ----------
@app.get("/")
def root():
    return {
        "message": f"Welcome to the {os.getenv('APP_NAME', 'LawVriksh Blog API')}!",
        "docs_url": "/docs",
        "health_url": "/api/health",
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}
