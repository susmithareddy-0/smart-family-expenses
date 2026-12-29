from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.routers import auth, families, expenses, income, predictions

app = FastAPI(title="Smart Family Expense & Financial System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(families.router)
app.include_router(expenses.router)
app.include_router(income.router)
app.include_router(predictions.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "database": "mongodb"}


# Serve your frontend directly from FastAPI on port 8000
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")