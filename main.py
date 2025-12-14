from fastapi import FastAPI
from client_routes import client_router

app = FastAPI()
app.include_router(client_router)


# para rodar o server uvicorn main:app --reload

#endpoints - /ordens

#Restapi - get, post, patch, delete