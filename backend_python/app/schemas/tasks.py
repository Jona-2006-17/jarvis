import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, Field


class Task(BaseModel):
    title : str = Field(min_length=3, max_length=100)
    due_date: datetime.date

class CreateTask(Task):
    pass

class ResponseTask(Task):
    id: int
    status : str
    created_at: Optional[datetime.datetime] = None
    started_at: Optional[datetime.datetime] = None
    done_at: Optional[datetime.datetime] = None
    
    model_config = ConfigDict(from_attributes=True) 

class ResponseTasksBlock(BaseModel):
    en_progreso: List[ResponseTask]
    vence_hoy: List[ResponseTask]
    proximas: List[ResponseTask]

    model_config = ConfigDict(from_attributes=True) 


    


