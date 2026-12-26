from fastapi import FastAPI
from .routes import router

app = FastAPI(title="App2 Calculator Practice API")
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}
