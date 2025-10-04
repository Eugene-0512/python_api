from fastapi import FastAPI
from . import models
from .database import engine, SQLALCHEMY_DATABASE_URL

print(">>> CONNECTING TO DB:", SQLALCHEMY_DATABASE_URL)
conn = engine.connect()
print(">>> CONNECTED:", conn.get_isolation_level())

print(">>> CREATING TABLES...")
models.Base.metadata.create_all(bind=engine)
print(">>> DONE CREATING TABLES")

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}