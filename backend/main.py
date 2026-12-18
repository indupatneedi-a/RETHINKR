import os
from dotenv import load_dotenv
from fastapi import FastAPI
from supabase import create_client

load_dotenv()

app = FastAPI(title="RETHINKR API")
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))


@app.get("/")
def home():
    return {"message": "RETHINKR backend is running ♻️"}


@app.get("/db-test")
def db_test():
    result = supabase.table("profiles").select("*").execute()
    return {"database": "connected", "profiles_found": len(result.data)}
