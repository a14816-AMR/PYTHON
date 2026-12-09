from models import Task, User, db
from sqlalchemy.orm import sessionmaker
from functools import wraps

Session = sessionmaker(bind=db)


## Decorador
def manage_session(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with Session() as session:
            try:
                result = func(session, *args, **kwargs)
                session.commit()
                return result
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")
                return None
    return wrapper


@manage_session
def register_task(session, tsk: Task):
    if not session.get(User, tsk.user):
        raise ValueError(f"User with id {tsk.user} does not exist")
    session.add(tsk)
    print("Task created with success")


@manage_session
def list_tasks(session):
    return [(t.id, t.task, t.duration, t.start_date, t.user, t.state)
            for t in session.query(Task).order_by(Task.id).all()]


@manage_session
def edit_task(session, id: int, udt: Task):
    task_found = session.get(Task, id)
    if not task_found:
        raise ValueError("Task not found")
    if not session.get(User, udt.user):
        raise ValueError(f"User with id {udt.user} does not exist")
    task_found.update_task(udt.task, udt.duration, udt.start_date, udt.user, udt.state)
    print("Task updated with success")


@manage_session
def delete_task(session, id_tsk: int):
    tsk = session.get(Task, id_tsk)
    if not tsk:
        raise ValueError("Task not found")
    session.delete(tsk)
    print("Task deleted with success")
