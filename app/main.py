from fastapi import FastAPI

app = FastAPI(
    title="TechNova Employee Management API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "TechNova Backend Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }