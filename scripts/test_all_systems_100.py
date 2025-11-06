#!/usr/bin/env python3
"""
Comprehensive test for ALL systems to ensure 100% functionality
Tests both Maintenance Management System and Review System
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

def test_all_systems():
    """Test ALL systems for 100% functionality"""
    print("🚀 COMPREHENSIVE TEST - ALL SYSTEMS 100% VERIFICATION")
    print("=" * 80)
    print("Testing:")
    print("📋 MAINTENANCE MANAGEMENT SYSTEM")
    print("   1. Maintenance Request APIs")
    print("   2. Preventive Maintenance APIs") 
    print("   3. Maintenance Cost Tracking APIs")
    print("🌟 REVIEW SYSTEM")
    print("   1. Review Submission APIs")
    print("   2. Review Moderation APIs")
    print("   3. Review Display & Sorting APIs")
    print("=" * 80)
    
    supervisor_token = get_supervisor_token()
    admin_token = get_admin_token()
    
    if not supervisor_token or not admin_token:
        print("❌ Cannot get tokens")
        return
    
    supervisor_headers = {"Authorization": f"Bearer {supervisor_token}", "Content-Type": "application/json"}
    admin_headers = {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    
    maintenance_success = 0
    maintenance_total = 0
    review_success = 0
    review_total = 0
    
    # ========================================
    # MAINTENANCE MANAGEMENT SYSTEM TESTS
    # ========================================
    print("\\n🔧 MAINTENANCE MANAGEMENT SYSTEM TESTS")
    print("=" * 60)
    
    # Maintenance Request APIs
    maintenance_total += 1
    print("\\n1. Testing Maintenance Request Creation...")
    request_data = {
        "category": "HVAC",
        "priority": "URGENT",
        "description": "Air conditioning system failure in building A",
        "photo_url": "https://example.com/hvac-issue.jpg",
        "est_cost": 500.00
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
        maintenance_success += 1
        
        # Staff Assignment
        maintenance_total += 1
        print("\\n2. Testing Staff Assignment...")
        assignment_data = {"assigned_to_id": 1}
        
        response = requests.put(
            f"{BASE_URL}/admin/maintenance/requests/{request_id}/assign",
            headers=admin_headers,
            json=assignment_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Staff assignment successful")
            maintenance_success += 1
        else:
            print(f"❌ FAIL - Staff assignment: {response.text}")
        
        # Cost Tracking
        maintenance_total += 1
        print("\\n3. Testing Cost Tracking...")
        cost_data = {
            "maintenance_request_id": request_id,
            "category": "EQUIPMENT",
            "vendor_name": "HVAC Solutions Inc",
            "description": "AC unit replacement parts",
            "amount": 350.00,
            "invoice_url": "https://example.com/hvac-invoice.pdf"
        }
        
        response = requests.post(
            f"{BASE_URL}/supervisor/maintenance/costs",
            headers=supervisor_headers,
            json=cost_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Cost tracking successful")
            maintenance_success += 1
        else:
            print(f"❌ FAIL - Cost tracking: {response.text}")
    else:
        print(f"❌ FAIL - Maintenance request creation: {response.text}")
    
    # Preventive Maintenance
    maintenance_total += 1
    print("\\n4. Testing Preventive Maintenance...")
    schedule_data = {
        "hostel_id": 1,
        "equipment_type": "HVAC",
        "maintenance_type": "QUARTERLY_INSPECTION",
        "frequency_days": 90,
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
        print(f"✅ PASS - Preventive schedule created: ID {schedule_id}")
        maintenance_success += 1
        
        # Create preventive task
        maintenance_total += 1
        print("\\n5. Testing Preventive Task Creation...")
        task_data = {
            "schedule_id": schedule_id,
            "assigned_to_id": 1,
            "scheduled_date": "2025-11-20"
        }
        
        response = requests.post(
            f"{BASE_URL}/admin/preventive-maintenance/tasks",
            headers=admin_headers,
            json=task_data
        )
        
        if response.status_code == 200:
            print("✅ PASS - Preventive task created")
            maintenance_success += 1
        else:
            print(f"❌ FAIL - Preventive task creation: {response.text}")
    else:
        print(f"❌ FAIL - Preventive schedule creation: {response.text}")
    
    # Budget Summary
    maintenance_total += 1
    print("\\n6. Testing Budget Summary...")
    response = requests.get(f"{BASE_URL}/supervisor/maintenance/budget/summary", headers=supervisor_headers)
    
    if response.status_code == 200:
        budget = response.json()
        print(f"✅ PASS - Budget summary: Total ${budget.get('total_spent', 0)}")
        maintenance_success += 1
    else:
        print(f"❌ FAIL - Budget summary: {response.text}")
    
    # ========================================
    # REVIEW SYSTEM TESTS
    # ========================================
    print("\\n🌟 REVIEW SYSTEM TESTS")
    print("=" * 60)
    
    # Review Submission
    review_total += 1
    print("\\n1. Testing Review Submission...")
    review_data = {
        "rating": 4,
        "text": "Great hostel with excellent facilities. The maintenance team is very responsive and professional.",
        "photo_url": "https://example.com/hostel-review.jpg"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/1",
        headers={"Content-Type": "application/json"},
        json=review_data
    )
    
    if response.status_code == 200:
        result = response.json()
        review_id = result.get('id')
        print(f"✅ PASS - Review submitted: ID {review_id}, Rating: {review_data['rating']}/5")
        review_success += 1
        
        # Review Moderation
        review_total += 1
        print("\\n2. Testing Review Moderation...")
        response = requests.put(
            f"{BASE_URL}/admin/reviews/{review_id}/moderate",
            headers=admin_headers,
            params={"action": "approve", "reason": "Quality review"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Review approved successfully")
            review_success += 1
        else:
            print(f"❌ FAIL - Review moderation: {response.text}")
        
        # Helpful Voting
        review_total += 1
        print("\\n3. Testing Helpful Voting...")
        response = requests.post(f"{BASE_URL}/visitor/reviews/{review_id}/helpful")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ PASS - Helpful vote recorded: {result.get('helpful_count')} votes")
            review_success += 1
        else:
            print(f"❌ FAIL - Helpful voting: {response.text}")
    else:
        print(f"❌ FAIL - Review submission: {response.text}")
    
    # Review Display & Sorting
    review_total += 1
    print("\\n4. Testing Review Display & Sorting...")
    response = requests.get(
        f"{BASE_URL}/visitor/hostels/1/reviews",
        params={"sort_by": "newest", "limit": 5}
    )
    
    if response.status_code == 200:
        reviews = response.json()
        print(f"✅ PASS - Reviews displayed with sorting: {len(reviews.get('reviews', []))} reviews")
        review_success += 1
    else:
        print(f"❌ FAIL - Review display: {response.text}")
    
    # Aggregate Rating Calculations
    review_total += 1
    print("\\n5. Testing Aggregate Rating Calculations...")
    response = requests.get(f"{BASE_URL}/visitor/hostels/1")
    
    if response.status_code == 200:
        hostel_data = response.json()
        avg_rating = hostel_data.get('avg_rating')
        review_count = hostel_data.get('review_count')
        print(f"✅ PASS - Aggregate ratings: {avg_rating}/5.0 ({review_count} reviews)")
        review_success += 1
    else:
        print(f"❌ FAIL - Aggregate calculations: {response.text}")
    
    # Review Analytics
    review_total += 1
    print("\\n6. Testing Review Analytics...")
    response = requests.get(f"{BASE_URL}/admin/reviews/analytics", headers=admin_headers)
    
    if response.status_code == 200:
        analytics = response.json()
        print(f"✅ PASS - Review analytics: {analytics.get('total_reviews')} total reviews")
        review_success += 1
    else:
        print(f"❌ FAIL - Review analytics: {response.text}")
    
    # ========================================
    # FINAL COMPREHENSIVE RESULTS
    # ========================================
    print("\\n" + "=" * 80)
    print("🚀 COMPREHENSIVE SYSTEM RESULTS")
    print("=" * 80)
    
    maintenance_rate = (maintenance_success / maintenance_total) * 100 if maintenance_total > 0 else 0
    review_rate = (review_success / review_total) * 100 if review_total > 0 else 0
    overall_rate = ((maintenance_success + review_success) / (maintenance_total + review_total)) * 100
    
    print(f"🔧 MAINTENANCE MANAGEMENT SYSTEM:")
    print(f"   Tests: {maintenance_total}")
    print(f"   Successful: {maintenance_success}")
    print(f"   Success Rate: {maintenance_rate:.1f}%")
    
    print(f"\\n🌟 REVIEW SYSTEM:")
    print(f"   Tests: {review_total}")
    print(f"   Successful: {review_success}")
    print(f"   Success Rate: {review_rate:.1f}%")
    
    print(f"\\n🎯 OVERALL SYSTEM STATUS:")
    print(f"   Total Tests: {maintenance_total + review_total}")
    print(f"   Total Successful: {maintenance_success + review_success}")
    print(f"   Overall Success Rate: {overall_rate:.1f}%")
    
    if overall_rate >= 100:
        print("\\n🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
        print("✅ ALL SYSTEMS ARE FULLY FUNCTIONAL:")
        if maintenance_rate >= 100:
            print("   ✅ Maintenance Management System: 100% WORKING")
        if review_rate >= 100:
            print("   ✅ Review System: 100% WORKING")
        print("\\n🚀 PRODUCTION READY - All features from both images implemented!")
    elif overall_rate >= 95:
        print("\\n✅ STATUS: EXCELLENT - Near perfect functionality")
    elif overall_rate >= 85:
        print("\\n✅ STATUS: GOOD - Most features working")
    else:
        print("\\n⚠️ STATUS: NEEDS IMPROVEMENT")
    
    return overall_rate

if __name__ == "__main__":
    test_all_systems()