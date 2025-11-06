#!/usr/bin/env python3
"""
Test student review endpoints with proper credentials
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def get_student_token():
    """Get student token"""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "student1@hostel.com", "password": "student123"},
        headers={"Content-Type": "application/json"}
    )
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def test_student_reviews():
    """Test student review functionality"""
    print("🎓 TESTING STUDENT REVIEW FUNCTIONALITY")
    print("=" * 50)
    
    token = get_student_token()
    if not token:
        print("❌ Cannot get student token")
        return
    
    print("✅ Student authentication successful")
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    
    # Test 1: Check if can review
    print("\n1. Testing review eligibility check...")
    response = requests.get(f"{BASE_URL}/student/reviews/can-review/1", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ Response: {response.json()}")
    
    # Test 2: Submit a review
    print("\n2. Testing review submission...")
    review_data = {
        "rating": 4,
        "text": "Great hostel! Clean rooms and friendly staff. Would recommend to other students."
    }
    response = requests.post(f"{BASE_URL}/student/reviews/1", headers=headers, json=review_data)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Review submitted: ID {result.get('id')}")
        print(f"   Message: {result.get('message')}")
    else:
        print(f"   Response: {response.text}")
    
    # Test 3: Get my reviews
    print("\n3. Testing my reviews retrieval...")
    response = requests.get(f"{BASE_URL}/student/reviews/my", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        reviews = response.json().get('reviews', [])
        print(f"   ✅ Found {len(reviews)} review(s)")
        for review in reviews:
            print(f"      - Review ID: {review['id']}, Rating: {review['rating']}, Approved: {review['is_approved']}")

if __name__ == "__main__":
    test_student_reviews()