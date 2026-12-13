"""Vercel FastAPI serverless entrypoint exposing CivicGram app instance."""

from backend.main import app

__all__ = ["app"]
