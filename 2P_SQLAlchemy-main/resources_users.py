from sqlalchemy.orm import sessionmaker
from models import User, db

def register_user(u: User):
    Session = sessionmaker() # Variavel q permite cirar uma conexão    
    #Context manager
    with Session(bind=db) as session:
        user_found = session.query(User).filter(User.username == u.username).first()
        # SELECT * FROM USERS WHERE username = u.username
        if user_found:
            raise ValueError("Already exits an user with this username")
        else: 
            try:
                session.add(u)
                session.commit()
                print("User created with success")
            except Exception as e:
                session.rollback()
                print(f"Error: {e}")


nu = User("admin", "Administrator", True,True)
register_user(nu)    