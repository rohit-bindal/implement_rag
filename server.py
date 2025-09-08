from fastapi import FastAPI
from rag_routes import router   

app = FastAPI()

app.include_router(router)