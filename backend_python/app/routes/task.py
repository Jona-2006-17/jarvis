from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.tasks import ResponseTask, CreateTask, ResponseTasksBlock
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import task as crud_task

router = APIRouter(
    prefix='/task',
    tags=['Tasks']
)


@router.post("/", status_code = status.HTTP_201_CREATED, response_model = ResponseTask)
def create_task(request: CreateTask, db: Session = Depends(get_db)):
    try:
        return crud_task.create_task(request, db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))


@router.put('/{id_task}/start', status_code=status.HTTP_200_OK, response_model=ResponseTask)
def start_task(id_task: int, db: Session = Depends(get_db)):
    try:
        return crud_task.update_task_start(id_task, db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.put('/{id_task}/done', status_code=status.HTTP_200_OK, response_model=ResponseTask)
def done_task(id_task: int, db: Session = Depends(get_db)):
    try:
        return crud_task.update_task_done(id_task, db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

@router.get("/today", status_code=status.HTTP_200_OK, response_model=ResponseTasksBlock)
def get_tasks(db: Session = Depends(get_db)):
    try:
        return crud_task.get_task_today(db)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
