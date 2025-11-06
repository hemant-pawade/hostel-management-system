#!/usr/bin/env python3
"""
Simple maintenance test to check what's working
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def get_supervisor_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "supervisor1@hostel.com", "password": "super123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_basic_maintenance():
    """Test basic maintenance functionality"""
    print("🔧 SIMPLE MAINTENANCE TEST")
    print("=" * 50)
    
    supervisor_token = get_supervisor_token()
    if not supervisor_token:
        print("❌ Cannot get supervisor token")
        return
    
    headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    
    # Test 1: Create maintenance request
    print("\n1. Creating maintenance request...")
    request_data = {
        "category": "PLUMBING",
        "priority": "HIGH",
        "description": "Test maintenance request",
        "est_cost": 100.00
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=headers,
        json=request_data
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        request_id = result.get('id')
        print(f"   ✅ Request created: ID {request_id}")
        
        # Test 2: View requests
        print("\n2. Viewing maintenance requests...")
        response = requests.get(f"{BASE_URL}/supervisor/maintenance/requests", headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            requests_data = response.json().get('requests', [])
            print(f"   ✅ Found {len(requests_data)} request(s)")
            
            if requests_data:
                latest_request = requests_data[-1]
                actual_id = latest_request.get('id')
                print(f"   Latest request ID: {actual_id}")
                
                # Test 3: Add cost with correct ID
                print(f"\n3. Adding cost to request {actual_id}...")
                cost_data = {
                    "maintenance_request_id": actual_id,
                    "category": "LABOR",
                    "vendor_name": "Test Vendor",
                    "description": "Test cost",
                    "amount": 50.00
                }
                
                response = requests.post(
                    f"{BASE_URL}/supervisor/maintenance/costs",
                    headers=headers,
                    json=cost_data
                )
                print(f"   Status: {response.status_code}")
                if response.status_code == 200:
                    print(f"   ✅ Cost added: {response.json()}")
                else:
                    print(f"   Response: {response.text}")
        else:
            print(f"   Response: {response.text}")
    else:
        print(f"   Response: {response.text}")
    
    # Test 4: Budget summary
    print("\n4. Testing budget summary...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/budget/summary", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ Budget summary: {response.json()}")
    else:
        print(f"   Response: {response.text}")

if __name__ == "__main__":
    test_basic_maintenance()