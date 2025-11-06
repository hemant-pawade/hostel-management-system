#!/usr/bin/env python3
"""
Test the specific failing endpoints to identify issues
"""
import requests
import json
from datetime import date

BASE_URL = "http://localhost:8000"

def get_tokens():
    """Get authentication tokens"""
    tokens = {}
    
    # Student token
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "student1@hostel.com", "password": "student123"},
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        tokens['student'] = response.json()["access_token"]
    
    # Supervisor token
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "supervisor1@hostel.com", "password": "super123"},
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        tokens['supervisor'] = response.json()["access_token"]
    
    return tokens

def test_failing_endpoints():
    """Test the specific failing endpoints"""
    print("🔍 TESTING FAILING ENDPOINTS")
    print("=" * 50)
    
    tokens = get_tokens()
    if len(tokens) < 2:
        print("❌ Cannot get tokens")
        return
    
    student_headers = {"Authorization": f"Bearer {tokens['student']}", "Content-Type": "application/json"}
    supervisor_headers = {"Authorization": f"Bearer {tokens['supervisor']}", "Content-Type": "application/json"}
    
    # Test 1: Student profile
    print("\\n1. Testing student profile...")
    response = requests.get(f"{BASE_URL}/student/profile", headers=student_headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print("   ✅ PASS - Student profile working")
    else:
        print(f"   ❌ FAIL - Student profile: {response.text}")
    
    # Test 2: Attendance marking
    print("\\n2. Testing attendance marking...")
    attendance_data = {
        "student_id": 2,
        "day": str(date.today()),
        "status": "PRESENT"
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/attendance/mark",
        headers=supervisor_headers,
        json=attendance_data
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print("   ✅ PASS - Attendance marking working")
    else:
        print(f"   ❌ FAIL - Attendance marking: {response.text}")
    
    # Test 3: Attendance retrieval
    print("\\n3. Testing attendance retrieval...")
    response = requests.get(f"{BASE_URL}/supervisor/attendance", headers=supervisor_headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        attendance = response.json()
        print(f"   ✅ PASS - Attendance retrieval: {len(attendance.get('attendance', []))} records")
    else:
        print(f"   ❌ FAIL - Attendance retrieval: {response.text}")

if __name__ == "__main__":
    test_failing_endpoints()