from fastapi import FastAPI

app = FastAPI(title="RETHINKR API")


@app.get("/")
def home():
    return {"message": "RETHINKR backend is running ♻️"}