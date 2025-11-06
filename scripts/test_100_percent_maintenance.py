#!/usr/bin/env python3
"""
Test to achieve 100% maintenance system functionality
"""
import requests
import json
from datetime import datetime, date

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

def test_100_percent_maintenance():
    """Test all maintenance features to achieve 100% success"""
    print("🎯 TESTING FOR 100% MAINTENANCE SYSTEM SUCCESS")
    print("=" * 70)
    
    supervisor_token = get_supervisor_token()
    admin_token = get_admin_token()
    
    if not supervisor_token or not admin_token:
        print("❌ Cannot get tokens")
        return
    
    supervisor_headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    admin_headers = {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    
    success_count = 0
    total_tests = 0
    
    # ========================================
    # SECTION 1: MAINTENANCE REQUEST APIs
    # ========================================
    print("\\n📋 SECTION 1: MAINTENANCE REQUEST APIs")
    print("-" * 50)
    
    # Test 1: Create maintenance request
    total_tests += 1
    print("\\n1. Creating maintenance request...")
    request_data = {
        "category": "ELECTRICAL",
        "priority": "HIGH",
        "description": "100% test maintenance request",
        "photo_url": "https://example.com/test.jpg",
        "est_cost": 300.00
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=supervisor_headers,
        json=request_data
    )
    
    if response.status_code == 200:
        result = response.json()
        request_id = result.get('id')
        print(f"✅ PASS - Request created: ID {request_id}")
        success_count += 1
        
        # Test 2: Staff assignment (FIXED)
        total_tests += 1
        print(f"\\n2. Testing staff assignment...")
        assignment_data = {
            "assigned_to_id": 1  # Admin user ID
        }
        
        response = requests.put(
            f"{BASE_URL}/admin/maintenance/requests/{request_id}/assign",
            headers=admin_headers,
            json=assignment_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Staff assignment successful")
            success_count += 1
        else:
            print(f"❌ FAIL - Staff assignment: {response.text}")
        
        # Test 3: Status update (NEW)
        total_tests += 1
        print(f"\\n3. Testing status update...")
        status_data = {
            "status": "IN_PROGRESS"
        }
        
        response = requests.put(
            f"{BASE_URL}/supervisor/maintenance/requests/{request_id}/status",
            headers=supervisor_headers,
            json=status_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Status update successful")
            success_count += 1
        else:
            print(f"❌ FAIL - Status update: {response.text}")
        
        # Test 4: Add cost tracking
        total_tests += 1
        print(f"\\n4. Testing cost tracking...")
        cost_data = {
            "maintenance_request_id": request_id,
            "category": "MATERIALS",
            "vendor_name": "100% Test Vendor",
            "description": "Test materials cost",
            "amount": 200.00,
            "invoice_url": "https://example.com/invoice.pdf"
        }
        
        response = requests.post(
            f"{BASE_URL}/supervisor/maintenance/costs",
            headers=supervisor_headers,
            json=cost_data
        )
        
        if response.status_code == 200:
            cost_result = response.json()
            cost_id = cost_result.get('id')
            print(f"✅ PASS - Cost tracking: ID {cost_id}")
            success_count += 1
        else:
            print(f"❌ FAIL - Cost tracking: {response.text}")
    else:
        print(f"❌ FAIL - Request creation: {response.text}")
    
    # ========================================
    # SECTION 2: PREVENTIVE MAINTENANCE APIs
    # ========================================
    print("\\n📋 SECTION 2: PREVENTIVE MAINTENANCE APIs")
    print("-" * 50)
    
    # Test 5: Create preventive schedule
    total_tests += 1
    print("\\n5. Creating preventive maintenance schedule...")
    schedule_data = {
        "hostel_id": 1,
        "equipment_type": "ELECTRICAL",
        "maintenance_type": "WIRING_INSPECTION",
        "frequency_days": 365,
        "next_due": "2025-12-31"
    }
    
    response = requests.post(
        f"{BASE_URL}/admin/preventive-maintenance/schedules",
        headers=admin_headers,
        json=schedule_data
    )
    
    if response.status_code == 200:
        schedule_result = response.json()
        schedule_id = schedule_result.get('id')
        print(f"✅ PASS - Preventive schedule created: ID {schedule_id}")
        success_count += 1
        
        # Test 6: Create preventive task (FIXED)
        total_tests += 1
        print(f"\\n6. Testing preventive task creation...")
        task_data = {
            "schedule_id": schedule_id,
            "assigned_to_id": 1,  # Fixed: now integer instead of string
            "scheduled_date": "2025-11-15"
        }
        
        response = requests.post(
            f"{BASE_URL}/admin/preventive-maintenance/tasks",
            headers=admin_headers,
            json=task_data
        )
        
        if response.status_code == 200:
            task_result = response.json()
            task_id = task_result.get('id')
            print(f"✅ PASS - Preventive task created: ID {task_id}")
            success_count += 1
            
            # Test 7: Update preventive task
            total_tests += 1
            print(f"\\n7. Testing preventive task update...")
            task_update_data = {
                "status": "COMPLETED",
                "completed_date": "2025-11-15",
                "notes": "Task completed successfully",
                "cost": 5000  # $50.00 in cents
            }
            
            response = requests.put(
                f"{BASE_URL}/admin/preventive-maintenance/tasks/{task_id}",
                headers=admin_headers,
                json=task_update_data
            )
            
            if response.status_code == 200:
                print("✅ PASS - Preventive task update successful")
                success_count += 1
            else:
                print(f"❌ FAIL - Preventive task update: {response.text}")
        else:
            print(f"❌ FAIL - Preventive task creation: {response.text}")
    else:
        print(f"❌ FAIL - Preventive schedule creation: {response.text}")
    
    # ========================================
    # SECTION 3: COST TRACKING APIs
    # ========================================
    print("\\n📋 SECTION 3: MAINTENANCE COST TRACKING APIs")
    print("-" * 50)
    
    # Test 8: Budget summary
    total_tests += 1
    print("\\n8. Testing budget summary...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/budget/summary", headers=supervisor_headers)
    
    if response.status_code == 200:
        budget = response.json()
        print(f"✅ PASS - Budget summary: Total ${budget.get('total_spent', 0)}")
        success_count += 1
    else:
        print(f"❌ FAIL - Budget summary: {response.text}")
    
    # Test 9: Admin cost overview
    total_tests += 1
    print("\\n9. Testing admin cost overview...")
    response = requests.get(f"{BASE_URL}/admin/maintenance/costs", headers=admin_headers)
    
    if response.status_code == 200:
        costs = response.json()
        print(f"✅ PASS - Admin cost overview: {len(costs.get('costs', []))} entries")
        success_count += 1
    else:
        print(f"❌ FAIL - Admin cost overview: {response.text}")
    
    # Test 10: Budget allocation report
    total_tests += 1
    print("\\n10. Testing budget allocation report...")
    response = requests.get(f"{BASE_URL}/admin/maintenance/budget/allocation", headers=admin_headers)
    
    if response.status_code == 200:
        allocation = response.json()
        print(f"✅ PASS - Budget allocation report generated")
        success_count += 1
    else:
        print(f"❌ FAIL - Budget allocation report: {response.text}")
    
    # ========================================
    # FINAL RESULTS
    # ========================================
    print("\\n" + "=" * 70)
    print("🎯 FINAL MAINTENANCE SYSTEM RESULTS")
    print("=" * 70)
    
    success_rate = (success_count / total_tests) * 100
    print(f"Total Tests: {total_tests}")
    print(f"Successful: {success_count}")
    print(f"Success Rate: {success_rate:.1f}%")
    
    if success_rate >= 100:
        print("🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
    elif success_rate >= 95:
        print("✅ STATUS: EXCELLENT - Near perfect functionality")
    elif success_rate >= 85:
        print("✅ STATUS: GOOD - Most features working")
    else:
        print("⚠️ STATUS: NEEDS IMPROVEMENT")
    
    return success_rate

if __name__ == "__main__":
    test_100_percent_maintenance()