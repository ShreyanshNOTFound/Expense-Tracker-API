# importing modules and files
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import expense
from app.api.routes import auth
from app.api.routes import user
from app.config.config import settings
from app.config.config import settings

# initializing the fastapi obj
app = FastAPI(
    title="Expense Tracker API",
    version=settings.api_version,
    description=settings.api_description,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# including all the routers
app.include_router(expense.router)
app.include_router(auth.router)
app.include_router(user.router)


# home endpoint
@app.get("/")
def home():
    return {
        "message": "Expense Tracker API",
        "version": settings.api_version,
        "description": settings.api_description,
        "docs": "/docs",
        "redoc": "/redoc",
        "status": "running",
    }
