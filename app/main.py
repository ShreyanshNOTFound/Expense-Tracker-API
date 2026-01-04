# importing the modules and files
from fastapi import FastAPI
from app.api.routes.routes import router
from app.utils.constants import API_VERSION, API_DESCRPTION

# initializing the fastapi obj
app = FastAPI(
    title="Expense Tracker API",
    version=API_VERSION,
    description=API_DESCRPTION,
)
app.include_router(router)