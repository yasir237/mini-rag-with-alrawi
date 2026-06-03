from pydantic import BaseModel, Field, validator
from typing import Optional
from bson.objectid import ObjectId

class Project(BaseModel):
    _id: Optional[ObjectId]

    project_id: str = Field(..., min_length=1) # just num and alpha

    @validator('project_id')
    def validate_project_id(cls, value):
        if not value.isalnum():
            raise ValueError("Project id is should be alphanumeric")
        return value


    class Config:
        arbitrary_type_allowed = True

