#!/usr/bin/env python3
"""
Simple script to show login credentials and generate curl commands
"""

def show_login_info():
    """Display login information and curl commands"""
    print("🔐 Hostel Management API - Login Information")
    print("=" * 60)
    
    print("\n📋 Default Users Created:")
    print("-" * 40)
    
    users = [
        {"role": "SUPER_ADMIN", "email": "admin@hostel.com", "password": "admin123", "description": "Full system access"},
        {"role": "ADMIN", "email": "admin1@hostel.com", "password": "admin123", "description": "Hostel management"},
        {"role": "SUPERVISOR", "email": "supervisor1@hostel.com", "password": "super123", "description": "Maintenance & attendance"},
        {"role": "STUDENT", "email": "student1@hostel.com", "password": "student123", "description": "Reviews & complaints"},
        {"role": "STUDENT", "email": "student2@hostel.com", "password": "student123", "description": "Reviews & complaints"},
    ]
    
    for user in users:
        print(f"👤 {user['role']:<12} | {user['email']:<25} | {user['password']:<10} | {user['description']}")
    
    print("\n🌐 API Endpoints:")
    print("-" * 40)
    print("• Server: http://localhost:8000")
    print("• Swagger UI: http://localhost:8000/docs")
    print("• ReDoc: http://localhost:8000/redoc")
    
    print("\n🔑 Login Examples (cURL):")
    print("-" * 40)
    
    for user in users[:3]:  # Show first 3 users
        print(f"\n# Login as {user['role']}:")
        print(f'curl -X POST "http://localhost:8000/auth/login" \\')
        print(f'  -H "Content-Type: application/json" \\')
        print(f'  -d \'{{"email": "{user["email"]}", "password": "{user["password"]}"}}\'')
    
    print("\n🛡️ Using the Token:")
    print("-" * 40)
    print("1. Copy the access_token from login response")
    print("2. Use it in Authorization header:")
    print('   curl -H "Authorization: Bearer YOUR_TOKEN_HERE" \\')
    print('        "http://localhost:8000/admin/hostels"')
    
    print("\n📚 Quick Start:")
    print("-" * 40)
    print("1. Make sure server is running: uvicorn app.main:app --reload")
    print("2. Visit: http://localhost:8000/docs")
    print("3. Click on /auth/login endpoint")
    print("4. Try it out with any credentials above")
    print("5. Copy the token and click 'Authorize' button")
    print("6. Enter: Bearer YOUR_TOKEN_HERE")
    print("7. Now test any protected endpoint!")
    
    print("\n✨ Happy Testing!")

if __name__ == "__main__":
    show_login_info()