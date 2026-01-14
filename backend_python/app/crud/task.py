from app.schemas.tasks import CreateTask
from sqlalchemy.orm import Session
from app.models.tasks import Task
from datetime import date, datetime

def create_task(request: CreateTask, db:Session):
    new_task = Task(**request.model_dump())
    new_task.created_at = datetime.now()
    new_task.status = 'pending'
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def update_task_start(id_task: int, db: Session):
    task = db.query(Task).filter(Task.id == id_task).first()

    if not task:
        raise ValueError(f"No se encontro una tarea con el id: {id_task}")
    
    task.started_at = datetime.now()
    task.status = "in_progress"

    db.commit()
    db.refresh(task)
    return task

def update_task_done(id_task: int, db: Session):
    task = db.query(Task).filter(Task.id == id_task).first()

    if not task:
        raise ValueError(f"No se encontro una tarea con el id: {id_task}")

    task.done_at = datetime.now()
    task.status = 'done'

    db.commit()
    db.refresh(task)

    return task    

def get_task_today(db:Session):
    today = date.today()
    tasks = db.query(Task).filter(Task.status == "in_progress").all()
    
    tasks_today = db.query(Task).filter(Task.due_date == today).all()
    tasks_today_next = db.query(Task).filter(Task.due_date > today).all()
    
    return {
        'en_progreso': tasks,
        'vence_hoy': tasks_today,
        'proximas': tasks_today_next
    }


