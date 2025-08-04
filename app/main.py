from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import crud, database, schemas
from .database import engine, get_db

app = FastAPI(title="ACMEVita_API")

database.Base.metadata.create_all(bind=engine)

@app.post("/departments/", response_model=schemas.Department)
def create_department(department: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    db_department = crud.get_department_by_name(db, name=department.name)
    if db_department:
        raise HTTPException(status_code=400, detail="Department with this name already registered")
    return crud.create_department(db=db, department=department)

@app.get("/departments/", response_model=List[schemas.Department])
def read_departments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    departments = crud.get_departments(db, skip=skip, limit=limit)
    return departments

@app.post("/collaborators/", response_model=schemas.Collaborator)
def create_collaborator(collaborator: schemas.CollaboratorCreate, db: Session = Depends(get_db)):
    return crud.create_collaborator(db=db, collaborator=collaborator)

@app.get("/collaborators/", response_model=List[schemas.Collaborator])
def read_collaborators(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    collaborators = crud.get_collaborators(db, skip=skip, limit=limit)
    return collaborators

@app.post("/collaborators/{collaborator_id}/dependents/", response_model=schemas.Dependent)
def create_dependent_for_collaborator(
    collaborator_id: int, dependent: schemas.DependentCreate, db: Session = Depends(get_db)
):
    db_collaborator = crud.get_collaborator_by_id(db, collaborator_id=collaborator_id)
    if db_collaborator is None:
        raise HTTPException(status_code=404, detail="Collaborator not found")
    return crud.create_dependent_for_collaborator(db=db, dependent=dependent, collaborator_id=collaborator_id)
