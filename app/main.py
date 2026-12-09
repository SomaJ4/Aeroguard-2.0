from fastapi import FastAPI , HTTPException , Depends
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError  
from sqlalchemy.orm import Session
from app.database import engine , get_db

app = FastAPI(
    title = "Aeroguard API",
    description = "Intelligent Fleet management platform",
    version = "0.1.0"
)

@app.get("/health")
def health_check():
    return{
        "status":"healthy",
        "service":"aeroguard-backend"
    }

@app.get("/health/db")
def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return{
            "status":"healthy",
            "database":"connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail = "Database Connection Failed"
        )

@app.get("/health/db-session")
def database_session_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return{
        "status":"healthy",
        "database":"connected",
        "session":"working"
    }