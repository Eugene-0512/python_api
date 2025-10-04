import uvicorn
from app.app import app

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000, reload=True, log_level="info")


"""import uvicorn

from fastapi import FastAPI
app = FastAPI()


if __name__ == "__main__":
    uvicorn.run("app.app:app", host="localhost", log_level="info")"""

# ------    uvicorn main:app --reload
# python main.py
# pip install -r .\requirements.txt
# pip install --upgrade pip
# pip list
# .\venv\Scripts\activate                   activate new environment
# deactivate