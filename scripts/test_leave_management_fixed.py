#!/usr/bin/env python3
"""
Test Leave Management System with correct endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def get_student_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "student1@hostel.com", "password": "student123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def get_supervisor_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "supervisor1@hostel.com", "password": "super123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_leave_management():
    """Test Leave Management System with correct endpoints"""
    print("📝 TESTING LEAVE APPLICATION MANAGEMENT")
    print("=" * 60)
    
    student_token = get_student_token()
    supervisor_token = get_supervisor_token()
    
    if not all([student_token, supervisor_token]):
        print("❌ Cannot get required tokens")
        return
    
    student_headers = {"Authorization": f"Bearer {student_token}", "Content-Type": "application/json"}
    supervisor_headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    
    success_count = 0
    total_tests = 0
    
    # Test 1: Student leave request submission
    total_tests += 1
    print("\\n1. Testing student leave request submission...")
    leave_data = {
        "start": "2025-12-20",
        "end": "2025-12-25", 
        "reason": "Winter vacation - visiting family for holidays"
    }
    
    response = requests.post(
        f"{BASE_URL}/student/leave/apply",
        headers=student_headers,
        json=leave_data,
        params={"hostel_id": 1}
    )
    
    if response.status_code == 200:
        leave_result = response.json()
        leave_id = leave_result.get('id')
        print(f"✅ PASS - Student leave request submitted: ID {leave_id}")
        print(f"   Duration: {leave_data['start']} to {leave_data['end']}")
        success_count += 1
        
        # Test 2: Get student's own leave requests
        total_tests += 1
        print("\\n2. Testing student's leave request history...")
        response = requests.get(f"{BASE_URL}/student/leave/my", headers=student_headers)
        
        if response.status_code == 200:
            my_requests = response.json()
            print(f"✅ PASS - Student leave history: {len(my_requests.get('requests', []))} requests")
            success_count += 1
        else:
            print(f"❌ FAIL - Student leave history: {response.text}")
        
        # Test 3: Leave balance tracking
        total_tests += 1
        print("\\n3. Testing leave balance tracking...")
        response = requests.get(f"{BASE_URL}/student/leave/balance", headers=student_headers)
        
        if response.status_code == 200:
            balance_data = response.json()
            print(f"✅ PASS - Leave balance tracking:")
            print(f"   Total Leave Days: {balance_data.get('total_days')}")
            print(f"   Used Days: {balance_data.get('used_days')}")
            print(f"   Remaining Days: {balance_data.get('remaining_days')}")
            print(f"   Pending Requests: {balance_data.get('pending_requests')}")
            success_count += 1
        else:
            print(f"❌ FAIL - Leave balance tracking: {response.text}")
        
        # Test 4: Supervisor approval workflow
        total_tests += 1
        print("\\n4. Testing supervisor approval workflow...")
        response = requests.put(
            f"{BASE_URL}/supervisor/leave/requests/{leave_id}/review",
            headers=supervisor_headers,
            params={"status": "APPROVED"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Supervisor approval workflow successful")
            success_count += 1
        else:
            print(f"❌ FAIL - Supervisor approval workflow: {response.text}")
        
        # Test 5: Supervisor leave request management
        total_tests += 1
        print("\\n5. Testing supervisor leave request management...")
        response = requests.get(f"{BASE_URL}/supervisor/leave/requests", headers=supervisor_headers)
        
        if response.status_code == 200:
            leave_requests = response.json()
            print(f"✅ PASS - Supervisor leave management: {len(leave_requests.get('requests', []))} requests")
            success_count += 1
        else:
            print(f"❌ FAIL - Supervisor leave management: {response.text}")
        
        # Test 6: Leave request cancellation
        total_tests += 1
        print("\\n6. Testing leave request cancellation...")
        
        # Create another leave request to cancel
        cancel_leave_data = {
            "start": "2025-11-30",
            "end": "2025-12-02",
            "reason": "Test leave request for cancellation"
        }
        
        response = requests.post(
            f"{BASE_URL}/student/leave/apply",
            headers=student_headers,
            json=cancel_leave_data,
            params={"hostel_id": 1}
        )
        
        if response.status_code == 200:
            cancel_leave_id = response.json().get('id')
            
            # Now cancel it
            response = requests.put(
                f"{BASE_URL}/student/leave/{cancel_leave_id}/cancel",
                headers=student_headers
            )
            
            if response.status_code == 200:
                print("✅ PASS - Leave request cancellation successful")
                success_count += 1
            else:
                print(f"❌ FAIL - Leave request cancellation: {response.text}")
        else:
            print(f"❌ FAIL - Could not create leave request to cancel: {response.text}")
    else:
        print(f"❌ FAIL - Student leave request submission: {response.text}")
    
    # Results
    print("\\n" + "=" * 60)
    print("📝 LEAVE MANAGEMENT SYSTEM RESULTS")
    print("=" * 60)
    
    success_rate = (success_count / total_tests) * 100 if total_tests > 0 else 0
    print(f"Total Tests: {total_tests}")
    print(f"Successful: {success_count}")
    print(f"Success Rate: {success_rate:.1f}%")
    
    if success_rate >= 100:
        print("🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
        print("✅ Leave Application Management is fully functional:")
        print("   ✅ Student leave requests")
        print("   ✅ Supervisor approval workflows") 
        print("   ✅ Leave balance tracking")
        print("   ✅ Request cancellation")
        print("   ✅ Leave history management")
    elif success_rate >= 95:
        print("✅ STATUS: EXCELLENT - Near perfect functionality")
    elif success_rate >= 85:
        print("✅ STATUS: GOOD - Most features working")
    else:
        print("⚠️ STATUS: NEEDS IMPROVEMENT")
    
    return success_rate

if __name__ == "__main__":
    test_leave_management()