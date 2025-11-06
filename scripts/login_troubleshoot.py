#!/usr/bin/env python3
"""
Comprehensive login troubleshooting tool
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import json
from app.core.database import SessionLocal
from app.models.user import User

BASE_URL = "http://localhost:8000"

def check_server_status():
    """Check if server is running"""
    try:
        response = requests.get(f"{BASE_URL}/docs", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running")
            return True
        else:
            print(f"❌ Server responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server. Make sure it's running on http://localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Server check failed: {e}")
        return False

def list_all_users():
    """List all users in database with their credentials"""
    print("\n👥 ALL USERS IN DATABASE:")
    print("=" * 60)
    
    db = SessionLocal()
    users = db.query(User).all()
    
    if not users:
        print("❌ No users found in database!")
        print("💡 Run: python scripts/seed_data.py")
        db.close()
        return []
    
    print(f"{'Email':<30} {'Role':<15} {'Name':<20} {'Active'}")
    print("-" * 70)
    
    user_list = []
    for user in users:
        status = "✅" if user.is_active else "❌"
        print(f"{user.email:<30} {user.role:<15} {user.full_name:<20} {status}")
        user_list.append({
            "email": user.email,
            "role": user.role,
            "name": user.full_name,
            "active": user.is_active
        })
    
    db.close()
    return user_list

def test_login_with_all_users():
    """Test login with all known user credentials"""
    print("\n🔐 TESTING LOGIN WITH ALL USERS:")
    print("=" * 60)
    
    # Known password mappings
    password_map = {
        "SUPER_ADMIN": "admin123",
        "ADMIN": "admin123",
        "SUPERVISOR": "super123", 
        "STUDENT": "student123",
        "admin": "admin123"  # lowercase role
    }
    
    users = list_all_users()
    working_logins = []
    
    for user in users:
        email = user["email"]
        role = user["role"]
        password = password_map.get(role, "admin123")
        
        print(f"\n🧪 Testing: {email} ({role})")
        
        try:
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": email, "password": password},
                headers={"Content-Type": "application/json"},
                timeout=10
            )
            
            if response.status_code == 200:
                token_data = response.json()
                print(f"   ✅ SUCCESS - Token: {token_data['access_token'][:30]}...")
                working_logins.append({
                    "email": email,
                    "password": password,
                    "role": role,
                    "token": token_data['access_token']
                })
            else:
                print(f"   ❌ FAILED - Status: {response.status_code}")
                print(f"      Error: {response.text}")
                
        except Exception as e:
            print(f"   ❌ ERROR - {e}")
    
    return working_logins

def test_protected_endpoint(working_logins):
    """Test protected endpoints with working tokens"""
    if not working_logins:
        print("\n❌ No working logins to test protected endpoints")
        return
    
    print("\n🛡️ TESTING PROTECTED ENDPOINTS:")
    print("=" * 60)
    
    # Test with first working login (usually admin)
    login = working_logins[0]
    token = login["token"]
    
    test_endpoints = [
        ("GET", "/admin/reviews/pending", "Admin Reviews"),
        ("GET", "/visitor/hostels", "Public Hostels"),
        ("GET", "/admin/maintenance/requests", "Maintenance Requests"),
    ]
    
    for method, endpoint, description in test_endpoints:
        try:
            headers = {"Authorization": f"Bearer {token}"}
            if method == "GET":
                response = requests.get(f"{BASE_URL}{endpoint}", headers=headers)
            
            status = "✅" if response.status_code == 200 else "❌"
            print(f"   {status} {method} {endpoint} - {description} (Status: {response.status_code})")
            
        except Exception as e:
            print(f"   ❌ {method} {endpoint} - Error: {e}")

def generate_curl_commands(working_logins):
    """Generate working curl commands"""
    if not working_logins:
        return
    
    print("\n📋 WORKING CURL COMMANDS:")
    print("=" * 60)
    
    for login in working_logins:
        print(f"\n# Login as {login['role']} ({login['email']}):")
        print(f"curl -X POST \"http://localhost:8000/auth/login\" \\")
        print(f"  -H \"Content-Type: application/json\" \\")
        print(f"  -d '{{\"email\": \"{login['email']}\", \"password\": \"{login['password']}\"}}'")

def main():
    """Main troubleshooting function"""
    print("🔍 COMPREHENSIVE LOGIN TROUBLESHOOTING")
    print("=" * 70)
    
    # Step 1: Check server
    if not check_server_status():
        print("\n💡 SOLUTION: Start the server with:")
        print("   uvicorn app.main:app --reload")
        return
    
    # Step 2: List users
    users = list_all_users()
    if not users:
        print("\n💡 SOLUTION: Create users with:")
        print("   python scripts/seed_data.py")
        return
    
    # Step 3: Test logins
    working_logins = test_login_with_all_users()
    
    # Step 4: Test protected endpoints
    test_protected_endpoint(working_logins)
    
    # Step 5: Generate curl commands
    generate_curl_commands(working_logins)
    
    # Final summary
    print("\n" + "=" * 70)
    print("📋 TROUBLESHOOTING SUMMARY")
    print("=" * 70)
    
    if working_logins:
        print(f"✅ Found {len(working_logins)} working login(s)")
        print("\n🎯 RECOMMENDED LOGIN:")
        best_login = working_logins[0]
        print(f"   Email: {best_login['email']}")
        print(f"   Password: {best_login['password']}")
        print(f"   Role: {best_login['role']}")
        
        print("\n🌐 QUICK TEST:")
        print("   1. Visit: http://localhost:8000/docs")
        print("   2. Click on /auth/login")
        print("   3. Use the credentials above")
        print("   4. Copy token and click 'Authorize'")
        
    else:
        print("❌ No working logins found!")
        print("\n💡 SOLUTIONS:")
        print("   1. Reset passwords: python scripts/fix_user_password.py")
        print("   2. Recreate users: python scripts/seed_data.py")
        print("   3. Check server logs for errors")

if __name__ == "__main__":
    main()