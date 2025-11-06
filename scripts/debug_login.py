#!/usr/bin/env python3
"""
Debug script to check login issues
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import verify_password, hash_password

def debug_user_login(email, password):
    """Debug login for a specific user"""
    db = SessionLocal()
    
    print(f"🔍 Debugging login for: {email}")
    print("-" * 40)
    
    # Find user
    user = db.query(User).filter(User.email == email).first()
    
    if not user:
        print("❌ User not found in database")
        db.close()
        return False
    
    print(f"✅ User found: {user.full_name} ({user.role})")
    print(f"📧 Email: {user.email}")
    print(f"🔐 Stored hash: {user.hashed_password[:50]}...")
    print(f"🔑 Input password: {password}")
    
    # Test password verification
    is_valid = verify_password(password, user.hashed_password)
    print(f"✅ Password valid: {is_valid}")
    
    if not is_valid:
        # Test with a fresh hash of the same password
        fresh_hash = hash_password(password)
        print(f"🆕 Fresh hash: {fresh_hash[:50]}...")
        fresh_verify = verify_password(password, fresh_hash)
        print(f"🔄 Fresh hash verify: {fresh_verify}")
    
    db.close()
    return is_valid

def reset_user_password(email, new_password):
    """Reset a user's password"""
    db = SessionLocal()
    
    user = db.query(User).filter(User.email == email).first()
    if not user:
        print(f"❌ User {email} not found")
        db.close()
        return False
    
    user.hashed_password = hash_password(new_password)
    db.commit()
    print(f"✅ Password reset for {email}")
    
    db.close()
    return True

if __name__ == "__main__":
    print("🐛 Login Debug Tool")
    print("=" * 50)
    
    # Test the main admin user
    email = "admin@hostel.com"
    password = "admin123"
    
    print(f"\n1. Testing login for {email}")
    if debug_user_login(email, password):
        print("✅ Login should work!")
    else:
        print("❌ Login will fail. Resetting password...")
        reset_user_password(email, password)
        print("🔄 Testing again after reset...")
        debug_user_login(email, password)
    
    # Test other users
    test_users = [
        ("admin1@hostel.com", "admin123"),
        ("student1@hostel.com", "student123"),
        ("supervisor1@hostel.com", "super123")
    ]
    
    for test_email, test_password in test_users:
        print(f"\n2. Testing {test_email}")
        if not debug_user_login(test_email, test_password):
            print("❌ Resetting password...")
            reset_user_password(test_email, test_password)
    
    print("\n" + "=" * 50)
    print("✨ Debug completed! Try logging in again.")