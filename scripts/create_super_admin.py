from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import hash_password

email = input("Email: ")
name = input("Full name: ")
password = input("Password: ")

db: Session = SessionLocal()
db.add(User(email=email, full_name=name, role="SUPER_ADMIN", hashed_password=hash_password(password)))
db.commit()
print("Super admin created")
db.close()
