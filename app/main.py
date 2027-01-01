from fastapi import FastAPI



app = FastAPI(
   title="FastAPI Server",
   version="1.0.1" 
)

@app.get("/") 
def home() :
    return {
        "message" : "API is working ..."
    }

from app.check_database_health import check
@app.get("/db-health") 
def check_database_health() :
    check()