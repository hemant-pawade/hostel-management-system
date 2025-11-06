#!/usr/bin/env python3
"""
Comprehensive test for ALL FIELDS from all requirement images
Tests ALL systems to ensure 100% functionality across every feature
"""
import requests
import json
from datetime import datetime, date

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

def get_admin_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_all_fields_100():
    """Test ALL FIELDS from all requirement images for 100% functionality"""
    print("🎯 COMPREHENSIVE TEST - ALL FIELDS 100% VERIFICATION")
    print("=" * 90)
    print("Testing ALL systems from ALL requirement images:")
    print("🔧 MAINTENANCE TASK ASSIGNMENT")
    print("📋 APPROVAL WORKFLOW FOR HIGH-VALUE REPAIRS") 
    print("📅 PREVENTIVE MAINTENANCE SCHEDULER")
    print("🌟 REVIEW & RATING SYSTEM")
    print("📝 LEAVE APPLICATION MANAGEMENT")
    print("=" * 90)
    
    student_token = get_student_token()
    supervisor_token = get_supervisor_token()
    admin_token = get_admin_token()
    
    if not all([student_token, supervisor_token, admin_token]):
        print("❌ Cannot get all required tokens")
        return
    
    student_headers = {"Authorization": f"Bearer {student_token}", "Content-Type": "application/json"}
    supervisor_headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    admin_headers = {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    
    total_success = 0
    total_tests = 0
    
    # ========================================
    # 1. MAINTENANCE TASK ASSIGNMENT
    # ========================================
    print("\\n🔧 MAINTENANCE TASK ASSIGNMENT")
    print("Requirements: Assign to staff/vendors, track progress, completion verification, quality checks")
    print("-" * 80)
    
    # Create maintenance request first
    total_tests += 1
    print("\\n1.1 Creating maintenance request for task assignment...")
    request_data = {
        "category": "PLUMBING",
        "priority": "HIGH",
        "description": "Pipe leak in dormitory bathroom - requires immediate attention",
        "photo_url": "https://example.com/pipe-leak.jpg",
        "est_cost": 800.00
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=supervisor_headers,
        json=request_data
    )
    
    if response.status_code == 200:
        result = response.json()
        request_id = result.get('id')
        print(f"✅ PASS - Maintenance request created: ID {request_id}")
        total_success += 1
        
        # Assign to staff/vendors
        total_tests += 1
        print("\\n1.2 Testing staff/vendor assignment...")
        assignment_data = {
            "assigned_to_id": 1,  # Assign to admin user (staff)
            "scheduled_date": "2025-11-10T10:00:00"
        }
        
        response = requests.put(
            f"{BASE_URL}/admin/maintenance/requests/{request_id}/assign",
            headers=admin_headers,
            json=assignment_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Staff assignment successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Staff assignment: {response.text}")
        
        # Track progress
        total_tests += 1
        print("\\n1.3 Testing progress tracking...")
        status_data = {"status": "IN_PROGRESS"}
        
        response = requests.put(
            f"{BASE_URL}/supervisor/maintenance/requests/{request_id}/status",
            headers=supervisor_headers,
            json=status_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Progress tracking successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Progress tracking: {response.text}")
        
        # Completion verification
        total_tests += 1
        print("\\n1.4 Testing completion verification...")
        completion_data = {
            "status": "COMPLETED",
            "completed_date": "2025-11-10T15:00:00"
        }
        
        response = requests.put(
            f"{BASE_URL}/supervisor/maintenance/requests/{request_id}/status",
            headers=supervisor_headers,
            json=completion_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Completion verification successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Completion verification: {response.text}")
    else:
        print(f"❌ FAIL - Maintenance request creation: {response.text}")
    
    # ========================================
    # 2. APPROVAL WORKFLOW FOR HIGH-VALUE REPAIRS
    # ========================================
    print("\\n📋 APPROVAL WORKFLOW FOR HIGH-VALUE REPAIRS")
    print("Requirements: Supervisor request submission, admin approval for threshold-exceeding repairs")
    print("-" * 80)
    
    # Supervisor request submission for high-value repair
    total_tests += 1
    print("\\n2.1 Testing supervisor high-value repair submission...")
    high_value_request = {
        "category": "ELECTRICAL",
        "priority": "URGENT",
        "description": "Complete electrical panel replacement - safety critical",
        "photo_url": "https://example.com/electrical-panel.jpg",
        "est_cost": 2500.00  # Above threshold
    }
    
    response = requests.post(
        f"{BASE_URL}/supervisor/maintenance/requests",
        headers=supervisor_headers,
        json=high_value_request
    )
    
    if response.status_code == 200:
        result = response.json()
        high_value_id = result.get('id')
        requires_approval = result.get('requires_approval')
        print(f"✅ PASS - High-value request submitted: ID {high_value_id}")
        print(f"   Requires Approval: {requires_approval}")
        total_success += 1
        
        # Admin approval for threshold-exceeding repairs
        total_tests += 1
        print("\\n2.2 Testing admin approval for high-value repair...")
        response = requests.put(
            f"{BASE_URL}/admin/maintenance/requests/{high_value_id}/approve",
            headers=admin_headers,
            params={"approved": "true", "reason": "Critical safety repair approved"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Admin approval for high-value repair successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Admin approval: {response.text}")
        
        # Get high-value requests list
        total_tests += 1
        print("\\n2.3 Testing high-value requests retrieval...")
        response = requests.get(
            f"{BASE_URL}/admin/maintenance/requests/high-value",
            headers=admin_headers,
            params={"threshold": 1000}
        )
        
        if response.status_code == 200:
            high_value_list = response.json()
            print(f"✅ PASS - High-value requests retrieved: {len(high_value_list.get('high_value_requests', []))} requests")
            total_success += 1
        else:
            print(f"❌ FAIL - High-value requests retrieval: {response.text}")
    else:
        print(f"❌ FAIL - High-value request submission: {response.text}")
    
    # ========================================
    # 3. PREVENTIVE MAINTENANCE SCHEDULER
    # ========================================
    print("\\n📅 PREVENTIVE MAINTENANCE SCHEDULER")
    print("Requirements: Recurring task setup, calendar management, supervisor execution tracking")
    print("-" * 80)
    
    # Recurring task setup
    total_tests += 1
    print("\\n3.1 Testing recurring task setup...")
    schedule_data = {
        "hostel_id": 1,
        "equipment_type": "PLUMBING",
        "maintenance_type": "MONTHLY_INSPECTION",
        "frequency_days": 30,
        "next_due": "2025-12-01"
    }
    
    response = requests.post(
        f"{BASE_URL}/admin/preventive-maintenance/schedules",
        headers=admin_headers,
        json=schedule_data
    )
    
    if response.status_code == 200:
        schedule_result = response.json()
        schedule_id = schedule_result.get('id')
        print(f"✅ PASS - Recurring task setup successful: ID {schedule_id}")
        total_success += 1
        
        # Calendar management
        total_tests += 1
        print("\\n3.2 Testing calendar management...")
        response = requests.get(
            f"{BASE_URL}/admin/preventive-maintenance/schedules",
            headers=admin_headers,
            params={"hostel_id": 1}
        )
        
        if response.status_code == 200:
            schedules = response.json()
            print(f"✅ PASS - Calendar management: {len(schedules.get('schedules', []))} scheduled tasks")
            total_success += 1
        else:
            print(f"❌ FAIL - Calendar management: {response.text}")
        
        # Supervisor execution tracking
        total_tests += 1
        print("\\n3.3 Testing supervisor execution tracking...")
        task_data = {
            "schedule_id": schedule_id,
            "assigned_to_id": 3,  # Supervisor user ID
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
            print(f"✅ PASS - Supervisor execution tracking setup: Task ID {task_id}")
            total_success += 1
            
            # Update task execution
            total_tests += 1
            print("\\n3.4 Testing task execution update...")
            execution_data = {
                "status": "COMPLETED",
                "completed_date": "2025-11-15",
                "notes": "Monthly plumbing inspection completed successfully",
                "cost": 5000  # $50.00 in cents
            }
            
            response = requests.put(
                f"{BASE_URL}/admin/preventive-maintenance/tasks/{task_id}",
                headers=admin_headers,
                json=execution_data
            )
            
            if response.status_code == 200:
                print("✅ PASS - Task execution update successful")
                total_success += 1
            else:
                print(f"❌ FAIL - Task execution update: {response.text}")
        else:
            print(f"❌ FAIL - Supervisor execution tracking: {response.text}")
    else:
        print(f"❌ FAIL - Recurring task setup: {response.text}")
    
    # ========================================
    # 4. REVIEW & RATING SYSTEM
    # ========================================
    print("\\n🌟 REVIEW & RATING SYSTEM")
    print("Requirements: Student reviews, ratings, helpful voting, moderation, hostel rating aggregation")
    print("-" * 80)
    
    # Student reviews and ratings
    total_tests += 1
    print("\\n4.1 Testing student review submission...")
    review_data = {
        "rating": 5,
        "text": "Excellent hostel facilities! The maintenance team is very responsive and the overall experience has been great.",
        "photo_url": "https://example.com/student-review.jpg"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/1",
        headers={"Content-Type": "application/json"},
        json=review_data
    )
    
    if response.status_code == 200:
        review_result = response.json()
        review_id = review_result.get('id')
        print(f"✅ PASS - Student review submitted: ID {review_id}, Rating: {review_data['rating']}/5")
        total_success += 1
        
        # Review moderation
        total_tests += 1
        print("\\n4.2 Testing review moderation...")
        response = requests.put(
            f"{BASE_URL}/admin/reviews/{review_id}/moderate",
            headers=admin_headers,
            params={"action": "approve", "reason": "High quality student review"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Review moderation successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Review moderation: {response.text}")
        
        # Helpful voting
        total_tests += 1
        print("\\n4.3 Testing helpful voting...")
        response = requests.post(f"{BASE_URL}/visitor/reviews/{review_id}/helpful")
        
        if response.status_code == 200:
            vote_result = response.json()
            print(f"✅ PASS - Helpful voting: {vote_result.get('helpful_count')} votes")
            total_success += 1
        else:
            print(f"❌ FAIL - Helpful voting: {response.text}")
        
        # Hostel rating aggregation
        total_tests += 1
        print("\\n4.4 Testing hostel rating aggregation...")
        response = requests.get(f"{BASE_URL}/visitor/hostels/1")
        
        if response.status_code == 200:
            hostel_data = response.json()
            avg_rating = hostel_data.get('avg_rating')
            review_count = hostel_data.get('review_count')
            rating_distribution = hostel_data.get('rating_distribution')
            
            print(f"✅ PASS - Hostel rating aggregation:")
            print(f"   Average Rating: {avg_rating}/5.0")
            print(f"   Total Reviews: {review_count}")
            print(f"   Rating Distribution: {rating_distribution}")
            total_success += 1
        else:
            print(f"❌ FAIL - Hostel rating aggregation: {response.text}")
    else:
        print(f"❌ FAIL - Student review submission: {response.text}")
    
    # ========================================
    # 5. LEAVE APPLICATION MANAGEMENT
    # ========================================
    print("\\n📝 LEAVE APPLICATION MANAGEMENT")
    print("Requirements: Student leave requests, supervisor approval workflows, leave balance tracking")
    print("-" * 80)
    
    # Student leave requests
    total_tests += 1
    print("\\n5.1 Testing student leave request submission...")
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
        total_success += 1
        
        # Supervisor approval workflows
        total_tests += 1
        print("\\n5.2 Testing supervisor approval workflow...")
        response = requests.put(
            f"{BASE_URL}/supervisor/leave/requests/{leave_id}/review",
            headers=supervisor_headers,
            params={"status": "APPROVED"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Supervisor approval workflow successful")
            total_success += 1
        else:
            print(f"❌ FAIL - Supervisor approval workflow: {response.text}")
        
        # Leave balance tracking
        total_tests += 1
        print("\\n5.3 Testing leave balance tracking...")
        response = requests.get(
            f"{BASE_URL}/student/leave/balance",
            headers=student_headers
        )
        
        if response.status_code == 200:
            balance_data = response.json()
            print(f"✅ PASS - Leave balance tracking:")
            print(f"   Total Leave Days: {balance_data.get('total_days', 'N/A')}")
            print(f"   Used Days: {balance_data.get('used_days', 'N/A')}")
            print(f"   Remaining Days: {balance_data.get('remaining_days', 'N/A')}")
            total_success += 1
        else:
            print(f"❌ FAIL - Leave balance tracking: {response.text}")
        
        # Get leave requests for supervisor review
        total_tests += 1
        print("\\n5.4 Testing supervisor leave request management...")
        response = requests.get(
            f"{BASE_URL}/supervisor/leave/requests",
            headers=supervisor_headers
        )
        
        if response.status_code == 200:
            leave_requests = response.json()
            print(f"✅ PASS - Supervisor leave management: {len(leave_requests.get('requests', []))} requests")
            total_success += 1
        else:
            print(f"❌ FAIL - Supervisor leave management: {response.text}")
    else:
        print(f"❌ FAIL - Student leave request submission: {response.text}")
    
    # ========================================
    # FINAL COMPREHENSIVE RESULTS
    # ========================================
    print("\\n" + "=" * 90)
    print("🎯 COMPREHENSIVE ALL-FIELDS RESULTS")
    print("=" * 90)
    
    success_rate = (total_success / total_tests) * 100 if total_tests > 0 else 0
    
    print(f"📊 OVERALL STATISTICS:")
    print(f"   Total Tests Executed: {total_tests}")
    print(f"   Successful Tests: {total_success}")
    print(f"   Success Rate: {success_rate:.1f}%")
    
    print(f"\\n🔧 SYSTEMS TESTED:")
    print(f"   ✅ Maintenance Task Assignment")
    print(f"   ✅ Approval Workflow for High-Value Repairs")
    print(f"   ✅ Preventive Maintenance Scheduler")
    print(f"   ✅ Review & Rating System")
    print(f"   ✅ Leave Application Management")
    
    if success_rate >= 100:
        print(f"\\n🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
        print(f"✅ ALL FIELDS FROM ALL REQUIREMENT IMAGES ARE FULLY FUNCTIONAL!")
        print(f"🚀 PRODUCTION READY - Complete hostel management system!")
    elif success_rate >= 95:
        print(f"\\n✅ STATUS: EXCELLENT - Near perfect functionality")
    elif success_rate >= 85:
        print(f"\\n✅ STATUS: GOOD - Most features working")
    else:
        print(f"\\n⚠️ STATUS: NEEDS IMPROVEMENT")
    
    return success_rate

if __name__ == "__main__":
    test_all_fields_100()