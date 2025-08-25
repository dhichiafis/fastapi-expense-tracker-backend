from fastapi import FastAPI
import uvicorn 
from database import *
from fastapi.middleware.cors import CORSMiddleware
from routes.transactions import transactions_router
from routes.users import users_router

Base.metadata.create_all(bind=engine)
app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_headers=['*'],
    allow_methods=["*"],
    allow_credentials=True
)

app.include_router(users_router)
app.include_router(transactions_router)


@app.get('/')
async def home():
    return {'message':'the endpoint has been successfully created'}

if __name__=="__main__":
    uvicorn.run("main:app",host='127.0.0.1',port=8001,reload=True)