from fastapi import FastAPI
from app.routes import router as items_router

app = FastAPI(
    title="API REST Items (Productos)",
    description="Servicio backend modular con FastAPI",
    version="1.0.0"
)

app.include_router(items_router)

@app.get("/", tags=["Health"])
def health_check():
    return {"status": "online", "version": "1.0.0"}