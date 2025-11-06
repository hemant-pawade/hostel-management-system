#!/usr/bin/env python3
"""
Comprehensive login test script
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import SessionLocal
from app.models.user import User
import json

def show_all_users():
    """Show all users in the database"""
    db = SessionLocal()
    users = db.query(User).all()
    
    print("👥 All Users in Database:")
    print("-" * 60)
    print(f"{'Email':<30} {'Role':<15} {'Name':<20}")
    print("-" * 60)
    
    for user in users:
        print(f"{user.email:<30} {user.role:<15} {user.full_name:<20}")
    
    db.close()
    return users

def generate_curl_commands():
    """Generate curl commands for all users"""
    db = SessionLocal()
    users = db.query(User).all()
    
    print("\n🔧 cURL Commands to Test:")
    print("-" * 60)
    
    # Default passwords based on role
    password_map = {
        "SUPER_ADMIN": "admin123",
        "ADMIN": "admin123", 
        "SUPERVISOR": "super123",
        "STUDENT": "student123"
    }
    
    for user in users:
        password = password_map.get(user.role, "admin123")
        print(f"\n# Test {user.role} - {user.email}")
        print(f'curl -X POST "http://localhost:8000/auth/login" \\')
        print(f'  -H "Content-Type: application/json" \\')
        print(f'  -d \'{{"email": "{user.email}", "password": "{password}"}}\'')
    
    db.close()

def generate_json_examples():
    """Generate JSON request examples"""
    db = SessionLocal()
    users = db.query(User).all()
    
    print("\n📝 JSON Request Body Examples:")
    print("-" * 60)
    
    password_map = {
        "SUPER_ADMIN": "admin123",
        "ADMIN": "admin123", 
        "SUPERVISOR": "super123",
        "STUDENT": "student123"
    }
    
    for user in users:
        password = password_map.get(user.role, "admin123")
        json_body = {
            "email": user.email,
            "password": password
        }
        print(f"\n# {user.role} - {user.full_name}")
        print(json.dumps(json_body, indent=2))
    
    db.close()

def show_common_issues():
    """Show common login issues and solutions"""
    print("\n🚨 Common Login Issues & Solutions:")
    print("-" * 60)
    
    issues = [
        {
            "issue": "Invalid credentials",
            "causes": [
                "Wrong email address (check spelling)",
                "Wrong password", 
                "User not created in database",
                "Case sensitivity in email"
            ],
            "solutions": [
                "Use exact email from database",
                "Run: python scripts/seed_data.py",
                "Check users: python scripts/debug_login.py"
            ]
        },
        {
            "issue": "Request format error",
            "causes": [
                "Missing Content-Type header",
                "Wrong JSON format",
                "Using wrong HTTP method"
            ],
            "solutions": [
                'Add header: "Content-Type: application/json"',
                "Use POST method",
                "Ensure valid JSON format"
            ]
        },
        {
            "issue": "Server not responding",
            "causes": [
                "Server not running",
                "Wrong port or URL"
            ],
            "solutions": [
                "Start server: uvicorn app.main:app --reload",
                "Check URL: http://localhost:8000"
            ]
        }
    ]
    
    for i, issue_info in enumerate(issues, 1):
        print(f"\n{i}. {issue_info['issue']}")
        print("   Possible causes:")
        for cause in issue_info['causes']:
            print(f"   • {cause}")
        print("   Solutions:")
        for solution in issue_info['solutions']:
            print(f"   ✓ {solution}")

if __name__ == "__main__":
    print("🔐 Complete Login Test & Debug Tool")
    print("=" * 70)
    
    # Show all users
    users = show_all_users()
    
    if not users:
        print("\n❌ No users found! Run: python scripts/seed_data.py")
        sys.exit(1)
    
    # Generate test commands
    generate_curl_commands()
    generate_json_examples()
    show_common_issues()
    
    print("\n" + "=" * 70)
    print("✨ Copy and paste any curl command above to test login!")
    print("🌐 Or visit: http://localhost:8000/docs to test in Swagger UI")