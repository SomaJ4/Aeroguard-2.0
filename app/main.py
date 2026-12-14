from fastapi import FastAPI , HTTPException , Depends , Response
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError  
from sqlalchemy.orm import Session
from app.database import engine , get_db
from app.schemas.incident import IncidentCreate , IncidentResponse , IncidentUpdate
from app.models.incident import Incident
from sqlalchemy import select
from uuid import UUID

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

    # incoming JSON ig on the LHS : on the RHS pydantic object this is 

    #your implementation here
    #WE HAVE to convert the pydantic object into an SQLAlchemy object
    #Add that SQLAlchemy Object to the current db session
    #and then commit the transaction to persist the flush 

@app.post("/incidents", response_model=IncidentResponse , status_code=201)
def create_incident(
    incident_data : IncidentCreate,
    db: Session = Depends(get_db)
):
    try:
        incident = Incident(**incident_data.model_dump())

        db.add(incident)
        db.commit()
        db.refresh(incident)

        return incident

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code = 500,
            detail = "Failed to Create incident"
        )


@app.get("/incidents",response_model=list[IncidentResponse])
def retrieve_incidents(db:Session=Depends(get_db)):

    # 1. Build a SELECT statement
    statement = select(Incident)
    # 2. Execute it
    result = db.execute(statement)
    # 3. Extract all Incident objects
    incidents = result.scalars().all()
    # 4. Return them
    return incidents


@app.get("/incidents/{incident_id}" , response_model=IncidentResponse)
def retrieve_incident(
    incident_id : UUID,
    db:Session = Depends(get_db)
):
    #1. Find the incident using its UUID
    # db.get(Incident , incident_id)
    #2. if it doesn't exists , raise HTTP 404
    # try:
    # statement = db.get(Incident , incident_id)
    # except.HTTP.raisexception
    incident = db.get(Incident , incident_id)

    if incident is None:
        raise HTTPException(
            status_code = 404 ,
            detail = "Incident not found"
        )

    return incident

@app.patch("/incidents/{incident_id}" , response_model = IncidentResponse)
def update_incident(
    incident_id:UUID,
    incident_data:IncidentUpdate,
    db:Session = Depends(get_db)
):
    # 1. Find the incident using db.get()
    incident = db.get(Incident , incident_id)

    # 2. If it doesn't exist, raise 404
    if incident is None:
        raise HTTPException(
            status_code = 404,
            detail = "Incident Not Found"
        )


    try:
        # 3. Update its status
        setattr(incident , "status" , incident_data.status)

        # 4. Commit the transaction
        db.commit()

        # 5. Refresh the object
        db.refresh(incident)

        # 6. Return the updated incident
        return incident

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code = 500,
            detail = "Failed to patch the incident"
        )

@app.delete("/incidents/{incident_id}" , status_code = 204)
def delete_incident(
    incident_id:UUID,
    db: Session = Depends(get_db)
):
    try:
        # 1. Find the incident
        incident = db.get(Incident , incident_id)

        # 2. If it doesn't exist, raise 404
        if incident is None:
            raise HTTPException(
                status_code = 404,
                detail = "Incident doesn't exist"
            )

        # 3. Delete the incident
        db.delete(incident)

        # 4. Commit the transaction
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code = 500,
            detail = "Failed to delete incident"
        )

    return Response(status_code=204)