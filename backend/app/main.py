
from fastapi import FastAPI
from app.routes import users, questions, submit

app = FastAPI()

app.include_router(users.router)
app.include_router(questions.router)
app.include_router(submit.router)

@app.get("/")
def root():
    return {"status": "Singapore Math API running"}
