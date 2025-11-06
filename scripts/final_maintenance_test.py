#!/usr/bin/env python3
"""
Final comprehensive maintenance test using actual created IDs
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

def get_admin_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_complete_maintenance_workflow():
    """Test complete maintenance workflow with real IDs"""
    print("🔧 FINAL MAINTENANCE SYSTEM TEST")
    print("=" * 60)
    
    supervisor_token = get_supervisor_token()
    admin_token = get_admin_token()
    
    if not supervisor_token or not admin_token:
        print("❌ Cannot get tokens")
        return
    
    supervisor_headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    admin_headers = {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    
    # Step 1: Create maintenance request
    print("\\n1. Creating maintenance request...")
    request_data = {
        "category": "PLUMBING",
        "priority": "HIGH",
        "description": "Final test maintenance request",
        "photo_url": "https://example.com/test-photo.jpg",
        "est_cost": 200.00
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=supervisor_headers,
        json=request_data
    )
    
    if response.status_code != 200:
        print(f"❌ Failed to create request: {response.text}")
        return
    
    result = response.json()
    request_id = result.get('id')
    print(f"✅ Request created: ID {request_id}")
    
    # Step 2: Get all requests to verify
    print("\\n2. Verifying request exists...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/requests", headers=supervisor_headers)
    if response.status_code == 200:
        requests_data = response.json().get('requests', [])
        found_request = next((r for r in requests_data if r['id'] == request_id), None)
        if found_request:
            print(f"✅ Request found in list: {found_request['description']}")
        else:
            print("❌ Request not found in list")
    
    # Step 3: Add cost tracking
    print(f"\\n3. Adding cost to request {request_id}...")
    cost_data = {
        "maintenance_request_id": request_id,
        "category": "LABOR",
        "vendor_name": "Final Test Vendor",
        "description": "Final test cost entry",
        "amount": 150.00,
        "invoice_url": "https://example.com/invoice-final.pdf"
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/costs",
        headers=supervisor_headers,
        json=cost_data
    )
    
    if response.status_code == 200:
        cost_result = response.json()
        cost_id = cost_result.get('id')
        print(f"✅ Cost added: ID {cost_id}")
        
        # Step 4: Update payment status
        print(f"\\n4. Updating payment status for cost {cost_id}...")
        response = requests.put(
            f"{BASE_URL}/supervisor/maintenance/costs/{cost_id}/payment?payment_status=PAID&payment_method=BANK_TRANSFER",
            headers=supervisor_headers
        )
        if response.status_code == 200:
            print("✅ Payment status updated")
        else:
            print(f"❌ Payment update failed: {response.text}")
    else:
        print(f"❌ Cost addition failed: {response.text}")
    
    # Step 5: Update request status (using admin)
    print(f"\\n5. Updating request status...")
    response = requests.put(
        f"{BASE_URL}/admin/maintenance/requests/{request_id}/assign",
        headers=admin_headers,
        json={"assigned_to_id": 1}  # Admin user ID
    )
    if response.status_code == 200:
        print("✅ Request assigned successfully")
    else:
        print(f"❌ Assignment failed: {response.text}")
    
    # Step 6: Test preventive maintenance
    print("\\n6. Testing preventive maintenance...")
    schedule_data = {
        "hostel_id": 1,
        "equipment_type": "PLUMBING",
        "maintenance_type": "PIPE_INSPECTION",
        "frequency_days": 180,
        "next_due": "2025-12-15"
    }
    
    response = requests.post(
        f"{BASE_URL}/admin/preventive-maintenance/schedules",
        headers=admin_headers,
        json=schedule_data
    )
    if response.status_code == 200:
        schedule_result = response.json()
        schedule_id = schedule_result.get('id')
        print(f"✅ Preventive schedule created: ID {schedule_id}")
    else:
        print(f"❌ Preventive schedule failed: {response.text}")
    
    # Step 7: Final budget summary
    print("\\n7. Final budget summary...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/budget/summary", headers=supervisor_headers)
    if response.status_code == 200:
        budget = response.json()
        print(f"✅ Budget Summary:")
        print(f"   Total Spent: ${budget.get('total_spent', 0)}")
        print(f"   Pending Payments: ${budget.get('pending_payments', 0)}")
        print(f"   Paid Amount: ${budget.get('paid_amount', 0)}")
        print(f"   Categories: {budget.get('category_breakdown', {})}")
    else:
        print(f"❌ Budget summary failed: {response.text}")
    
    print("\\n🎉 MAINTENANCE SYSTEM TEST COMPLETED!")

if __name__ == "__main__":
    test_complete_maintenance_workflow()