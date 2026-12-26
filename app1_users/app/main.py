
"""Main module for the App1 Users Practice API."""

from fastapi import FastAPI
from .routes import router

app = FastAPI(title="App1 Users Practice API")
app.include_router(router)


@app.get("/health")
def health():
    """Return the health status of the application."""
    return {"status": "ok"}
