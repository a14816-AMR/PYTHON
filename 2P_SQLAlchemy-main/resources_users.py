from sqlalchemy.orm import sessionmaker
from models import User, Task, db

Session = sessionmaker(bind=db)


def register_user(u: User):
    with Session() as session:
        if session.query(User).filter(User.username == u.username).first():
            print("Already exists a user with this username")
            return
        try:
            session.add(u)
            session.commit()
            print("User created with success")
        except Exception as e:
            session.rollback()
            print(f"Error: {e}")


def list_users():
    with Session() as session:
        return [(u.id, u.username, u.position, u.active, u.admin)
                for u in session.query(User).order_by(User.id).all()]


def edit_user(id: int, username, position, active, admin):
    with Session() as session:
        try:
            u = session.get(User, id)
            if not u:
                print("User not found")
                return
            u.username, u.position, u.active, u.admin = username, position, active, admin
            session.commit()
            print("User updated with success")
        except Exception as e:
            session.rollback()
            print(f"Error: {e}")


def delete_user(id: int):
    with Session() as session:
        try:
            u = session.get(User, id)
            if not u:
                print("User not found")
                return
            if session.query(Task).filter(Task.user == id).first():
                print("Cannot delete: this user still has tasks. Delete or reassign them first.")
                return
            session.delete(u)
            session.commit()
            print("User deleted with success")
        except Exception as e:
            session.rollback()
            print(f"Error: {e}")
