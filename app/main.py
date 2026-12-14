from fastapi import FastAPI, APIRouter
from app.routers import employee

app = FastAPI()

@app.get("/")
def root():
    return {'msg' : 'Hey I am building emplyoee management backend.'}


app.include_router(employee.router)