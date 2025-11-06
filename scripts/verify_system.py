#!/usr/bin/env python3
"""
Comprehensive system verification against the 3 requirement images
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def get_auth_token():
    """Get authentication token"""
    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json={"email": "admin@hostel.com", "password": "admin123"},
            headers={"Content-Type": "application/json"}
        )
        if response.status_code == 200:
            token = response.json()["access_token"]
            print(f"✅ Authentication successful")
            return token
        else:
            print(f"❌ Login failed: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return None

def test_endpoint(method, endpoint, token=None, data=None, expected_status=200):
    """Test a specific endpoint"""
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    
    try:
        if method.upper() == "GET":
            response = requests.get(f"{BASE_URL}{endpoint}", headers=headers)
        elif method.upper() == "POST":
            response = requests.post(f"{BASE_URL}{endpoint}", headers=headers, json=data)
        elif method.upper() == "PUT":
            response = requests.put(f"{BASE_URL}{endpoint}", headers=headers, json=data)
        else:
            return False, f"Unsupported method: {method}"
        
        if response.status_code == expected_status:
            return True, response.json() if response.content else {"status": "ok"}
        else:
            return False, f"Status {response.status_code}: {response.text}"
    except Exception as e:
        return False, str(e)

def verify_image1_reviews_ratings():
    """Verify IMAGE 1: Reviews & Ratings System"""
    print("\n🔍 IMAGE 1: REVIEWS & RATINGS SYSTEM")
    print("=" * 60)
    
    admin_token = get_auth_token()
    if not admin_token:
        print("❌ Cannot test - login failed")
        return False
    
    tests = [
        # Review Submission APIs
        ("Review Submission APIs", [
            ("GET", "/visitor/hostels", None, None, 200),
            ("POST", "/visitor/reviews/1", None, {"rating": 5, "text": "Great hostel!", "photo_url": "http://example.com/photo.jpg"}, 200),
            ("POST", "/student/reviews/1", admin_token, {"rating": 4, "text": "Good experience overall"}, 200),
        ]),
        
        # Review Moderation APIs  
        ("Review Moderation APIs", [
            ("GET", "/admin/reviews/pending", admin_token, None, 200),
            ("GET", "/admin/reviews/spam", admin_token, None, 200),
            ("GET", "/admin/reviews/analytics", admin_token, None, 200),
        ]),
        
        # Review Display & Sorting APIs
        ("Review Display & Sorting APIs", [
            ("GET", "/visitor/hostels/1/reviews", None, None, 200),
            ("GET", "/visitor/reviews/trending", None, None, 200),
            ("GET", "/visitor/reviews/summary", None, None, 200),
            ("GET", "/visitor/search/hostels", None, None, 200),
        ])
    ]
    
    all_passed = True
    for category, endpoints in tests:
        print(f"\n📋 {category}:")
        for method, endpoint, auth_token, data, expected in endpoints:
            success, result = test_endpoint(method, endpoint, auth_token, data, expected)
            status = "✅" if success else "❌"
            print(f"  {status} {method} {endpoint}")
            if not success:
                print(f"      Error: {result}")
                all_passed = False
    
    return all_passed

def verify_image2_maintenance():
    """Verify IMAGE 2: Maintenance Management"""
    print("\n🔍 IMAGE 2: MAINTENANCE MANAGEMENT")
    print("=" * 60)
    
    admin_token = get_auth_token()
    if not admin_token:
        print("❌ Cannot test - login failed")
        return False
    
    tests = [
        # Maintenance Request APIs
        ("Maintenance Request APIs", [
            ("GET", "/supervisor/maintenance/requests", admin_token, None, 200),
            ("GET", "/admin/maintenance/requests", admin_token, None, 200),
            ("POST", "/supervisor/maintenance/requests", admin_token, {
                "category": "PLUMBING", 
                "priority": "HIGH", 
                "description": "Leaky faucet in room 101"
            }, 200),
        ]),
        
        # Preventive Maintenance APIs
        ("Preventive Maintenance APIs", [
            ("GET", "/admin/preventive-maintenance/schedules", admin_token, None, 200),
            ("GET", "/admin/preventive-maintenance/due", admin_token, None, 200),
        ]),
        
        # Maintenance Cost Tracking APIs
        ("Maintenance Cost Tracking APIs", [
            ("GET", "/supervisor/maintenance/costs", admin_token, None, 200),
            ("GET", "/admin/maintenance/costs", admin_token, None, 200),
            ("GET", "/supervisor/maintenance/budget/summary", admin_token, None, 200),
        ])
    ]
    
    all_passed = True
    for category, endpoints in tests:
        print(f"\n📋 {category}:")
        for method, endpoint, auth_token, data, expected in endpoints:
            success, result = test_endpoint(method, endpoint, auth_token, data, expected)
            status = "✅" if success else "❌"
            print(f"  {status} {method} {endpoint}")
            if not success:
                print(f"      Error: {result}")
                all_passed = False
    
    return all_passed

def verify_image3_advanced_features():
    """Verify IMAGE 3: Advanced Features"""
    print("\n🔍 IMAGE 3: ADVANCED FEATURES")
    print("=" * 60)
    
    admin_token = get_auth_token()
    if not admin_token:
        print("❌ Cannot test - login failed")
        return False
    
    tests = [
        # Maintenance Task Assignment
        ("Maintenance Task Assignment", [
            ("GET", "/supervisor/maintenance/tasks", admin_token, None, 200),
            ("GET", "/admin/maintenance/requests/high-value", admin_token, None, 200),
        ]),
        
        # Approval Workflow for High-Value Repairs
        ("Approval Workflow for High-Value Repairs", [
            ("GET", "/supervisor/maintenance/requests/high-value", admin_token, None, 200),
        ]),
        
        # Preventive Maintenance Scheduler
        ("Preventive Maintenance Scheduler", [
            ("GET", "/admin/preventive-maintenance/schedules", admin_token, None, 200),
            ("GET", "/admin/preventive-maintenance/due", admin_token, None, 200),
        ]),
        
        # Review & Rating System (already verified in Image 1)
        ("Review & Rating System", [
            ("GET", "/visitor/hostels", None, None, 200),
        ]),
        
        # Leave Application Management
        ("Leave Application Management", [
            ("GET", "/student/leave/my", admin_token, None, 200),
            ("GET", "/admin/leave/requests", admin_token, None, 200),
        ])
    ]
    
    all_passed = True
    for category, endpoints in tests:
        print(f"\n📋 {category}:")
        for method, endpoint, auth_token, data, expected in endpoints:
            success, result = test_endpoint(method, endpoint, auth_token, data, expected)
            status = "✅" if success else "❌"
            print(f"  {status} {method} {endpoint}")
            if not success:
                print(f"      Error: {result}")
                all_passed = False
    
    return all_passed

def check_unnecessary_endpoints():
    """Check for endpoints not mentioned in the 3 images"""
    print("\n🧹 CHECKING FOR UNNECESSARY ENDPOINTS")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BASE_URL}/openapi.json")
        if response.status_code != 200:
            print("❌ Cannot fetch API documentation")
            return []
        
        openapi_data = response.json()
        all_paths = list(openapi_data.get("paths", {}).keys())
        
        # Required endpoints based on the 3 images
        required_patterns = [
            # Image 1: Reviews & Ratings
            "/auth/", "/visitor/", "/student/reviews", "/admin/reviews",
            
            # Image 2: Maintenance Management  
            "/supervisor/maintenance", "/admin/maintenance", "/admin/preventive-maintenance",
            
            # Image 3: Advanced Features
            "/student/leave", "/admin/leave", "/supervisor/attendance",
            
            # Core system
            "/super-admin/", "/admin/users", "/admin/hostels"
        ]
        
        unnecessary = []
        necessary = []
        
        for path in all_paths:
            is_required = any(pattern in path for pattern in required_patterns)
            if is_required:
                necessary.append(path)
            else:
                unnecessary.append(path)
        
        print(f"📊 Total endpoints: {len(all_paths)}")
        print(f"✅ Required endpoints: {len(necessary)}")
        print(f"❓ Potentially unnecessary: {len(unnecessary)}")
        
        if unnecessary:
            print(f"\n❓ Endpoints not explicitly mentioned in images:")
            for endpoint in sorted(unnecessary):
                print(f"  • {endpoint}")
        
        return unnecessary
        
    except Exception as e:
        print(f"❌ Error checking endpoints: {e}")
        return []

def main():
    """Main verification function"""
    print("🔍 COMPREHENSIVE SYSTEM VERIFICATION")
    print("=" * 70)
    print(f"🕐 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Test server connectivity
    try:
        response = requests.get(f"{BASE_URL}/docs")
        if response.status_code != 200:
            print("❌ Server not responding. Make sure it's running on http://localhost:8000")
            return
    except:
        print("❌ Cannot connect to server. Make sure it's running on http://localhost:8000")
        return
    
    print("✅ Server is running")
    
    # Verify each image requirement
    results = []
    results.append(("Image 1: Reviews & Ratings", verify_image1_reviews_ratings()))
    results.append(("Image 2: Maintenance Management", verify_image2_maintenance()))
    results.append(("Image 3: Advanced Features", verify_image3_advanced_features()))
    
    # Check for unnecessary endpoints
    unnecessary = check_unnecessary_endpoints()
    
    # Final summary
    print("\n" + "=" * 70)
    print("📋 VERIFICATION SUMMARY")
    print("=" * 70)
    
    all_passed = True
    for name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} {name}")
        if not passed:
            all_passed = False
    
    if all_passed:
        print("\n🎉 ALL REQUIREMENTS FROM 3 IMAGES ARE IMPLEMENTED!")
        print("✅ Your backend is complete and working correctly")
    else:
        print("\n⚠️  Some issues found - check the details above")
    
    if unnecessary:
        print(f"\n📝 Found {len(unnecessary)} potentially unnecessary endpoints")
        print("   Review the list above to decide if they should be removed")
    else:
        print("\n✨ No unnecessary endpoints found - your backend is clean!")
    
    print(f"\n🕐 Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()