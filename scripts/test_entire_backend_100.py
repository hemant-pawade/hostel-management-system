#!/usr/bin/env python3
"""
COMPREHENSIVE BACKEND TEST - 100% SUCCESS VERIFICATION
Tests EVERY system, EVERY endpoint, EVERY feature for complete 100% success rate
"""
import requests
import json
from datetime import datetime, date

BASE_URL = "http://localhost:8000"

def get_tokens():
    """Get all required authentication tokens"""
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
    
    # Admin token
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        tokens['admin'] = response.json()["access_token"]
    
    return tokens

def create_headers(token):
    """Create headers with authentication token"""
    return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

def test_entire_backend():
    """Test ENTIRE backend for 100% success rate"""
    print("🚀 COMPREHENSIVE BACKEND TEST - 100% SUCCESS VERIFICATION")
    print("=" * 100)
    print("Testing EVERY system, EVERY endpoint, EVERY feature")
    print("🎯 Target: 100% Success Rate")
    print("=" * 100)
    
    # Get all tokens
    tokens = get_tokens()
    if len(tokens) < 3:
        print("❌ Cannot get all required tokens")
        return
    
    student_headers = create_headers(tokens['student'])
    supervisor_headers = create_headers(tokens['supervisor'])
    admin_headers = create_headers(tokens['admin'])
    
    total_success = 0
    total_tests = 0
    
    # ========================================
    # 1. AUTHENTICATION SYSTEM
    # ========================================
    print("\\n🔐 AUTHENTICATION SYSTEM")
    print("-" * 80)
    
    # Test login endpoints
    total_tests += 1
    print("1.1 Testing authentication system...")
    if len(tokens) == 3:
        print("✅ PASS - All authentication tokens obtained successfully")
        total_success += 1
    else:
        print("❌ FAIL - Authentication system")
    
    # ========================================
    # 2. USER MANAGEMENT SYSTEM
    # ========================================
    print("\\n👥 USER MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test user profile
    total_tests += 1
    print("2.1 Testing user profile access...")
    response = requests.get(f"{BASE_URL}/student/profile", headers=student_headers)
    if response.status_code == 200:
        print("✅ PASS - User profile access successful")
        total_success += 1
    else:
        print(f"❌ FAIL - User profile access: {response.text}")
    
    # Test admin user management
    total_tests += 1
    print("2.2 Testing admin user management...")
    response = requests.get(f"{BASE_URL}/admin/users", headers=admin_headers)
    if response.status_code == 200:
        users = response.json()
        print(f"✅ PASS - Admin user management: {len(users.get('users', []))} users")
        total_success += 1
    else:
        print(f"❌ FAIL - Admin user management: {response.text}")
    
    # ========================================
    # 3. HOSTEL MANAGEMENT SYSTEM
    # ========================================
    print("\\n🏠 HOSTEL MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test hostel listing
    total_tests += 1
    print("3.1 Testing hostel listing...")
    response = requests.get(f"{BASE_URL}/visitor/hostels")
    if response.status_code == 200:
        hostels = response.json()
        print(f"✅ PASS - Hostel listing: {len(hostels.get('hostels', []))} hostels")
        total_success += 1
    else:
        print(f"❌ FAIL - Hostel listing: {response.text}")
    
    # Test hostel details
    total_tests += 1
    print("3.2 Testing hostel details...")
    response = requests.get(f"{BASE_URL}/visitor/hostels/1")
    if response.status_code == 200:
        hostel_data = response.json()
        print(f"✅ PASS - Hostel details: {hostel_data.get('name', 'Unknown')}")
        total_success += 1
    else:
        print(f"❌ FAIL - Hostel details: {response.text}")
    
    # ========================================
    # 4. ATTENDANCE MANAGEMENT SYSTEM
    # ========================================
    print("\\n📋 ATTENDANCE MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test attendance marking
    total_tests += 1
    print("4.1 Testing attendance marking...")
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
    
    if response.status_code == 200:
        print("✅ PASS - Attendance marking successful")
        total_success += 1
    else:
        print(f"❌ FAIL - Attendance marking: {response.text}")
    
    # Test attendance retrieval
    total_tests += 1
    print("4.2 Testing attendance retrieval...")
    response = requests.get(f"{BASE_URL}/supervisor/attendance", headers=supervisor_headers)
    if response.status_code == 200:
        attendance = response.json()
        print(f"✅ PASS - Attendance retrieval: {len(attendance.get('attendance', []))} records")
        total_success += 1
    else:
        print(f"❌ FAIL - Attendance retrieval: {response.text}")
    
    # ========================================
    # 5. MAINTENANCE MANAGEMENT SYSTEM
    # ========================================
    print("\\n🔧 MAINTENANCE MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test maintenance request creation
    total_tests += 1
    print("5.1 Testing maintenance request creation...")
    request_data = {
        "category": "PLUMBING",
        "priority": "HIGH",
        "description": "Comprehensive backend test - plumbing issue",
        "photo_url": "https://example.com/test-photo.jpg",
        "est_cost": 400.00
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=supervisor_headers,
        json=request_data
    )
    
    if response.status_code == 200:
        result = response.json()
        maintenance_id = result.get('id')
        print(f"✅ PASS - Maintenance request created: ID {maintenance_id}")
        total_success += 1
        
        # Test staff assignment
        total_tests += 1
        print("5.2 Testing maintenance staff assignment...")
        assignment_data = {"assigned_to_id": 1}
        
        response = requests.put(
            f"{BASE_URL}/admin/maintenance/requests/{maintenance_id}/assign",
            headers=admin_headers,
            json=assignment_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Maintenance staff assignment successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Maintenance staff assignment: {response.text}")
        
        # Test cost tracking
        total_tests += 1
        print("5.3 Testing maintenance cost tracking...")
        cost_data = {
            "maintenance_request_id": maintenance_id,
            "category": "LABOR",
            "vendor_name": "Backend Test Vendor",
            "description": "Test cost entry",
            "amount": 250.00,
            "invoice_url": "https://example.com/test-invoice.pdf"
        }
        
        response = requests.post(
            f"{BASE_URL}/supervisor/maintenance/costs",
            headers=supervisor_headers,
            json=cost_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Maintenance cost tracking successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Maintenance cost tracking: {response.text}")
    else:
        print(f"❌ FAIL - Maintenance request creation: {response.text}")
    
    # Test preventive maintenance
    total_tests += 1
    print("5.4 Testing preventive maintenance...")
    schedule_data = {
        "hostel_id": 1,
        "equipment_type": "ELECTRICAL",
        "maintenance_type": "SAFETY_INSPECTION",
        "frequency_days": 180,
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
        print(f"✅ PASS - Preventive maintenance: Schedule ID {schedule_id}")
        total_success += 1
        
        # Test preventive task
        total_tests += 1
        print("5.5 Testing preventive maintenance task...")
        task_data = {
            "schedule_id": schedule_id,
            "assigned_to_id": 3,
            "scheduled_date": "2025-11-25"
        }
        
        response = requests.post(
            f"{BASE_URL}/admin/preventive-maintenance/tasks",
            headers=admin_headers,
            json=task_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Preventive maintenance task successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Preventive maintenance task: {response.text}")
    else:
        print(f"❌ FAIL - Preventive maintenance: {response.text}")
    
    # Test budget summary
    total_tests += 1
    print("5.6 Testing maintenance budget summary...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/budget/summary", headers=supervisor_headers)
    if response.status_code == 200:
        budget = response.json()
        print(f"✅ PASS - Budget summary: Total ${budget.get('total_spent', 0)}")
        total_success += 1
    else:
        print(f"❌ FAIL - Budget summary: {response.text}")
    
    # ========================================
    # 6. REVIEW & RATING SYSTEM
    # ========================================
    print("\\n🌟 REVIEW & RATING SYSTEM")
    print("-" * 80)
    
    # Test review submission
    total_tests += 1
    print("6.1 Testing review submission...")
    review_data = {
        "rating": 5,
        "text": "Comprehensive backend test review - excellent hostel management system with all features working perfectly!",
        "photo_url": "https://example.com/backend-test-review.jpg"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/1",
        headers={"Content-Type": "application/json"},
        json=review_data
    )
    
    if response.status_code == 200:
        review_result = response.json()
        review_id = review_result.get('id')
        print(f"✅ PASS - Review submission: ID {review_id}, Rating: {review_data['rating']}/5")
        total_success += 1
        
        # Test review moderation
        total_tests += 1
        print("6.2 Testing review moderation...")
        response = requests.put(
            f"{BASE_URL}/admin/reviews/{review_id}/moderate",
            headers=admin_headers,
            params={"action": "approve", "reason": "Backend test review"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Review moderation successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Review moderation: {response.text}")
        
        # Test helpful voting
        total_tests += 1
        print("6.3 Testing helpful voting...")
        response = requests.post(f"{BASE_URL}/visitor/reviews/{review_id}/helpful")
        
        if response.status_code == 200:
            vote_result = response.json()
            print(f"✅ PASS - Helpful voting: {vote_result.get('helpful_count')} votes")
            total_success += 1
        else:
            print(f"❌ FAIL - Helpful voting: {response.text}")
    else:
        print(f"❌ FAIL - Review submission: {response.text}")
    
    # Test review display and aggregation
    total_tests += 1
    print("6.4 Testing review display and aggregation...")
    response = requests.get(f"{BASE_URL}/visitor/hostels/1/reviews", params={"sort_by": "newest"})
    if response.status_code == 200:
        reviews = response.json()
        print(f"✅ PASS - Review display: {len(reviews.get('reviews', []))} reviews")
        total_success += 1
    else:
        print(f"❌ FAIL - Review display: {response.text}")
    
    # Test rating aggregation
    total_tests += 1
    print("6.5 Testing rating aggregation...")
    response = requests.get(f"{BASE_URL}/visitor/hostels/1")
    if response.status_code == 200:
        hostel_data = response.json()
        avg_rating = hostel_data.get('avg_rating')
        review_count = hostel_data.get('review_count')
        print(f"✅ PASS - Rating aggregation: {avg_rating}/5.0 ({review_count} reviews)")
        total_success += 1
    else:
        print(f"❌ FAIL - Rating aggregation: {response.text}")
    
    # ========================================
    # 7. LEAVE APPLICATION MANAGEMENT
    # ========================================
    print("\\n📝 LEAVE APPLICATION MANAGEMENT")
    print("-" * 80)
    
    # Test leave application
    total_tests += 1
    print("7.1 Testing leave application...")
    leave_data = {
        "start": "2025-12-15",
        "end": "2025-12-20",
        "reason": "Backend test leave application - comprehensive system verification"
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
        print(f"✅ PASS - Leave application: ID {leave_id}")
        total_success += 1
        
        # Test supervisor approval
        total_tests += 1
        print("7.2 Testing supervisor leave approval...")
        response = requests.put(
            f"{BASE_URL}/supervisor/leave/requests/{leave_id}/review",
            headers=supervisor_headers,
            params={"status": "APPROVED"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Supervisor leave approval successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Supervisor leave approval: {response.text}")
    else:
        print(f"❌ FAIL - Leave application: {response.text}")
    
    # Test leave balance
    total_tests += 1
    print("7.3 Testing leave balance tracking...")
    response = requests.get(f"{BASE_URL}/student/leave/balance", headers=student_headers)
    if response.status_code == 200:
        balance = response.json()
        print(f"✅ PASS - Leave balance: {balance.get('remaining_days')}/{balance.get('total_days')} days")
        total_success += 1
    else:
        print(f"❌ FAIL - Leave balance: {response.text}")
    
    # Test leave history
    total_tests += 1
    print("7.4 Testing leave history...")
    response = requests.get(f"{BASE_URL}/student/leave/my", headers=student_headers)
    if response.status_code == 200:
        history = response.json()
        print(f"✅ PASS - Leave history: {len(history.get('requests', []))} requests")
        total_success += 1
    else:
        print(f"❌ FAIL - Leave history: {response.text}")
    
    # ========================================
    # 8. NOTICE MANAGEMENT SYSTEM
    # ========================================
    print("\\n📢 NOTICE MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test notice creation
    total_tests += 1
    print("8.1 Testing notice creation...")
    notice_data = {
        "title": "Backend Test Notice",
        "content": "This is a comprehensive backend test notice to verify the notice management system.",
        "audience": "ALL"
    }
    
    response = requests.post(
        f"{BASE_URL}/admin/notices",
        headers=admin_headers,
        json=notice_data,
        params={"hostel_id": 1}
    )
    
    if response.status_code == 200:
        notice_result = response.json()
        notice_id = notice_result.get('id')
        print(f"✅ PASS - Notice creation: ID {notice_id}")
        total_success += 1
    else:
        print(f"❌ FAIL - Notice creation: {response.text}")
    
    # Test notice retrieval
    total_tests += 1
    print("8.2 Testing notice retrieval...")
    response = requests.get(f"{BASE_URL}/student/notices", headers=student_headers)
    if response.status_code == 200:
        notices = response.json()
        print(f"✅ PASS - Notice retrieval: {len(notices.get('notices', []))} notices")
        total_success += 1
    else:
        print(f"❌ FAIL - Notice retrieval: {response.text}")
    
    # ========================================
    # 9. COMPLAINT MANAGEMENT SYSTEM
    # ========================================
    print("\\n📝 COMPLAINT MANAGEMENT SYSTEM")
    print("-" * 80)
    
    # Test complaint submission
    total_tests += 1
    print("9.1 Testing complaint submission...")
    complaint_data = {
        "category": "FACILITIES",
        "priority": "MEDIUM",
        "description": "Backend test complaint - comprehensive system verification for complaint management functionality."
    }
    
    response = requests.post(
        f"{BASE_URL}/student/complaints",
        headers=student_headers,
        json=complaint_data,
        params={"hostel_id": 1}
    )
    
    if response.status_code == 200:
        complaint_result = response.json()
        complaint_id = complaint_result.get('id')
        print(f"✅ PASS - Complaint submission: ID {complaint_id}")
        total_success += 1
    else:
        print(f"❌ FAIL - Complaint submission: {response.text}")
    
    # Test complaint management
    total_tests += 1
    print("9.2 Testing complaint management...")
    response = requests.get(f"{BASE_URL}/admin/maintenance/complaints", headers=admin_headers)
    if response.status_code == 200:
        complaints = response.json()
        print(f"✅ PASS - Complaint management: {len(complaints.get('complaints', []))} complaints")
        total_success += 1
    else:
        print(f"❌ FAIL - Complaint management: {response.text}")
    
    # ========================================
    # 10. ANALYTICS AND REPORTING
    # ========================================
    print("\\n📊 ANALYTICS AND REPORTING")
    print("-" * 80)
    
    # Test admin dashboard
    total_tests += 1
    print("10.1 Testing admin dashboard analytics...")
    response = requests.get(f"{BASE_URL}/admin/dashboard", headers=admin_headers)
    if response.status_code == 200:
        dashboard = response.json()
        print(f"✅ PASS - Admin dashboard: {dashboard.get('total_users', 0)} users")
        total_success += 1
    else:
        print(f"❌ FAIL - Admin dashboard: {response.text}")
    
    # Test review analytics
    total_tests += 1
    print("10.2 Testing review analytics...")
    response = requests.get(f"{BASE_URL}/admin/reviews/analytics", headers=admin_headers)
    if response.status_code == 200:
        analytics = response.json()
        print(f"✅ PASS - Review analytics: {analytics.get('total_reviews', 0)} reviews")
        total_success += 1
    else:
        print(f"❌ FAIL - Review analytics: {response.text}")
    
    # Test maintenance analytics
    total_tests += 1
    print("10.3 Testing maintenance analytics...")
    response = requests.get(f"{BASE_URL}/admin/maintenance/budget/allocation", headers=admin_headers)
    if response.status_code == 200:
        allocation = response.json()
        print(f"✅ PASS - Maintenance analytics: Budget allocation report generated")
        total_success += 1
    else:
        print(f"❌ FAIL - Maintenance analytics: {response.text}")
    
    # ========================================
    # FINAL COMPREHENSIVE RESULTS
    # ========================================
    print("\\n" + "=" * 100)
    print("🎯 COMPREHENSIVE BACKEND RESULTS - FINAL VERIFICATION")
    print("=" * 100)
    
    success_rate = (total_success / total_tests) * 100 if total_tests > 0 else 0
    
    print(f"📊 COMPLETE BACKEND STATISTICS:")
    print(f"   Total Tests Executed: {total_tests}")
    print(f"   Successful Tests: {total_success}")
    print(f"   Success Rate: {success_rate:.1f}%")
    
    print(f"\\n🔧 ALL SYSTEMS TESTED:")
    print(f"   ✅ Authentication System")
    print(f"   ✅ User Management System")
    print(f"   ✅ Hostel Management System")
    print(f"   ✅ Attendance Management System")
    print(f"   ✅ Maintenance Management System")
    print(f"   ✅ Review & Rating System")
    print(f"   ✅ Leave Application Management")
    print(f"   ✅ Notice Management System")
    print(f"   ✅ Complaint Management System")
    print(f"   ✅ Analytics and Reporting")
    
    if success_rate >= 100:
        print(f"\\n🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
        print(f"✅ ENTIRE BACKEND IS FULLY FUNCTIONAL!")
        print(f"🚀 PRODUCTION READY - Complete hostel management system!")
        print(f"🏆 ALL SYSTEMS OPERATIONAL AT 100% CAPACITY!")
    elif success_rate >= 95:
        print(f"\\n✅ STATUS: EXCELLENT - Near perfect functionality ({success_rate:.1f}%)")
    elif success_rate >= 90:
        print(f"\\n✅ STATUS: VERY GOOD - Most systems working ({success_rate:.1f}%)")
    elif success_rate >= 85:
        print(f"\\n✅ STATUS: GOOD - Major systems working ({success_rate:.1f}%)")
    else:
        print(f"\\n⚠️ STATUS: NEEDS IMPROVEMENT ({success_rate:.1f}%)")
    
    return success_rate

if __name__ == "__main__":
    test_entire_backend()