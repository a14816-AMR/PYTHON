from models import Task, db
from sqlalchemy.orm import sessionmaker
from datetime  import datetime
from functools import wraps

Session = sessionmaker(bind=db, autocommit = False)

## Decorador
def manage_session(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with Session() as session: 
            try:
                result = func(session, *args, **kwargs)
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")
                return None
    return wrapper
@manage_session

def register_task(session, tsk: Task):
    tsk.save_task()
    print("Task created with success")

@manage_session
def edit_task (session, id:int , udt: Task):
    task_found: Task = session.get(Task, id)
    if not task_found:
        raise ValueError ("Task not found")
    
    task_found.update_task(udt.task, udt.duration, udt.start_date, udt.user, udt.state)
    print ("Task updated with success")
    task_found.save_task()


@manage_session
def delete_task(session, id_tsk: int):
    tsk = session.get(Task, id_tsk)
    if not tsk:
        raise ValueError ("Task not found")
    tsk.delete_task()
    print("Task deleted with success")


t = Task ("reunir com o chefe", 45, datetime(2026,12,25, 13, 30), 1)
register_task(t) 
