from sqlalchemy import Column, Integer, String, ForeignKey, create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

db_url = "sqlite:///test.db"

engine = create_engine(db_url, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    collaborators = relationship("Collaborator", back_populates="department")

class Collaborator(Base):
    __tablename__ = "collaborators"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="collaborators")
    dependents = relationship("Dependent", back_populates="collaborator")

class Dependent(Base):
    __tablename__ = "dependents"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    collaborator_id = Column(Integer, ForeignKey("collaborators.id"))
    collaborator = relationship("Collaborator", back_populates="dependents")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()