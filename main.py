from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from client_routes import client_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(client_router)


# para rodar o server uvicorn main:app --reload

#endpoints - /ordens

#Restapi - get, post, patch, delete