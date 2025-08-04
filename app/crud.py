from sqlalchemy.orm import Session
from . import database, schemas
# department functions
def get_department_by_name(db: Session, name: str):
    return db.query(database.Department).filter(database.Department.name == name).first()

def get_departments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Department).offset(skip).limit(limit).all()

def create_department(db: Session, department: schemas.DepartmentCreate):
    db_department = database.Department(name=department.name)
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

# collaborator functions
def create_collaborator(db: Session, collaborator: schemas.CollaboratorCreate):
    db_collaborator = database.Collaborator(**collaborator.model_dump())
    db.add(db_collaborator)
    db.commit()
    db.refresh(db_collaborator)
    return db_collaborator

def get_collaborators(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Collaborator).offset(skip).limit(limit).all()

def get_collaborator_by_id(db: Session, collaborator_id: int):
    return db.query(database.Collaborator).filter(database.Collaborator.id == collaborator_id).first()

# dependent functions
def create_dependent_for_collaborator(db: Session, dependent: schemas.DependentCreate, collaborator_id: int):
    db_dependent = database.Dependent(**dependent.model_dump(), collaborator_id=collaborator_id)
    db.add(db_dependent)
    db.commit()
    db.refresh(db_dependent)
    return db_dependent