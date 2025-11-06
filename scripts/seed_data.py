import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.user import User
from app.models.hostel import Hostel
from app.core.security import hash_password

if __name__ == "__main__":
    db: Session = SessionLocal()
    
    # Create super admin if not exists
    if not db.query(User).filter(User.role == "SUPER_ADMIN").first():
        super_admin = User(
            email="admin@hostel.com", 
            full_name="Super Admin", 
            role="SUPER_ADMIN", 
            hashed_password=hash_password("admin123")
        )
        db.add(super_admin)
        print("Created SUPER_ADMIN user: admin@hostel.com / admin123")
    
    # Create some sample hostels
    if not db.query(Hostel).first():
        hostels = [
            Hostel(name="Sunrise Hostel"),
            Hostel(name="Green Valley Hostel"),
            Hostel(name="City Center Hostel")
        ]
        for hostel in hostels:
            db.add(hostel)
        print("Created sample hostels")
    
    # Create sample users for different roles
    sample_users = [
        {"email": "admin1@hostel.com", "name": "John Admin", "role": "ADMIN", "password": "admin123"},
        {"email": "supervisor1@hostel.com", "name": "Jane Supervisor", "role": "SUPERVISOR", "password": "super123"},
        {"email": "student1@hostel.com", "name": "Bob Student", "role": "STUDENT", "password": "student123"},
        {"email": "student2@hostel.com", "name": "Alice Student", "role": "STUDENT", "password": "student123"},
    ]
    
    for user_data in sample_users:
        if not db.query(User).filter(User.email == user_data["email"]).first():
            user = User(
                email=user_data["email"],
                full_name=user_data["name"],
                role=user_data["role"],
                hashed_password=hash_password(user_data["password"])
            )
            db.add(user)
            print(f"Created {user_data['role']} user: {user_data['email']} / {user_data['password']}")
    
    db.commit()
    print("Database seeding completed!")
    db.close()
