#!/usr/bin/env python3
"""
Debug JWT token issues
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
from app.core.security import decode_token, create_access_token

BASE_URL = "http://localhost:8000"

def test_jwt_flow():
    """Test the complete JWT flow"""
    print("🔍 JWT Debug Test")
    print("=" * 40)
    
    # Step 1: Get token via API
    print("1. Getting token via API...")
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code != 200:
        print(f"❌ Login failed: {response.text}")
        return
    
    api_token = response.json()["access_token"]
    print(f"✅ API Token: {api_token[:50]}...")
    
    # Step 2: Test token decoding
    print("\n2. Testing token decoding...")
    try:
        decoded = decode_token(api_token)
        print(f"✅ Decoded payload: {decoded}")
    except Exception as e:
        print(f"❌ Decode failed: {e}")
        return
    
    # Step 3: Create a fresh token manually
    print("\n3. Creating fresh token...")
    try:
        fresh_token = create_access_token({"id": 1, "email": "admin@hostel.com", "role": "SUPER_ADMIN"})
        print(f"✅ Fresh Token: {fresh_token[:50]}...")
        
        # Test decoding fresh token
        fresh_decoded = decode_token(fresh_token)
        print(f"✅ Fresh Decoded: {fresh_decoded}")
    except Exception as e:
        print(f"❌ Fresh token failed: {e}")
        return
    
    # Step 4: Test both tokens with API
    print("\n4. Testing tokens with API...")
    
    for token_name, token in [("API Token", api_token), ("Fresh Token", fresh_token)]:
        headers = {"Authorization": f"Bearer {token}"}
        test_response = requests.get(f"{BASE_URL}/admin/reviews/pending", headers=headers)
        
        print(f"   {token_name}: Status {test_response.status_code}")
        if test_response.status_code != 200:
            print(f"      Error: {test_response.text}")

if __name__ == "__main__":
    test_jwt_flow()