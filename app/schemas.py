# schemas.py

from pydantic import BaseModel
from typing import List, Optional

# dependents schemas
class DependentBase(BaseModel):
    name: str

class DependentCreate(DependentBase):
    pass

class Dependent(DependentBase):
    id: int
    collaborator_id: int

    class Config:
        from_attributes = True

# collaborators schemas
class CollaboratorBase(BaseModel):
    full_name: str
    department_id: int

class CollaboratorCreate(CollaboratorBase):
    pass

class Collaborator(CollaboratorBase):
    id: int
    dependents: List[Dependent] = []

    class Config:
        from_attributes = True

# departments schemas
class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class Department(DepartmentBase):
    id: int

    class Config:
        from_attributes = True