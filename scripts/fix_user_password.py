#!/usr/bin/env python3
"""
Fix password for a specific user
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import hash_password

def fix_user_password(email, new_password):
    """Fix password for a specific user"""
    db = SessionLocal()
    
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user:
            print(f"❌ User {email} not found")
            return False
        
        print(f"🔍 Found user: {user.full_name} ({user.role})")
        print(f"🔐 Current hash: {user.hashed_password[:50]}...")
        
        # Update password
        new_hash = hash_password(new_password)
        print(f"🆕 New hash: {new_hash[:50]}...")
        
        # Use raw SQL to avoid foreign key issues
        from sqlalchemy import text
        db.execute(
            text("UPDATE users SET hashed_password = :hash WHERE email = :email"),
            {"hash": new_hash, "email": email}
        )
        db.commit()
        
        print(f"✅ Password updated for {email}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
        return False
    finally:
        db.close()

if __name__ == "__main__":
    print("🔧 Password Fix Tool")
    print("=" * 40)
    
    # Fix the hemant user password
    email = "hemant@gmail.com"
    password = "admin123"
    
    if fix_user_password(email, password):
        print(f"\n✨ You can now login with:")
        print(f"   Email: {email}")
        print(f"   Password: {password}")
        
        print(f"\n🧪 Test with curl:")
        print(f'curl -X POST "http://localhost:8000/auth/login" \\')
        print(f'  -H "Content-Type: application/json" \\')
        print(f'  -d \'{{"email": "{email}", "password": "{password}"}}\'')
    else:
        print("❌ Failed to fix password")