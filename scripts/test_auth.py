#!/usr/bin/env python3
"""
Test authentication manually
"""
import requests

BASE_URL = "http://localhost:8000"

# Get token
response = requests.post(
    f"{BASE_URL}/auth/login",
    json={"email": "admin@hostel.com", "password": "admin123"},
    headers={"Content-Type": "application/json"}
)

if response.status_code == 200:
    token = response.json()["access_token"]
    print(f"✅ Token obtained: {token[:50]}...")
    
    # Test protected endpoint
    headers = {"Authorization": f"Bearer {token}"}
    test_response = requests.get(f"{BASE_URL}/admin/reviews/pending", headers=headers)
    
    print(f"📊 Test endpoint status: {test_response.status_code}")
    if test_response.status_code == 200:
        print(f"✅ Protected endpoint works: {test_response.json()}")
    else:
        print(f"❌ Protected endpoint failed: {test_response.text}")
else:
    print(f"❌ Login failed: {response.text}")