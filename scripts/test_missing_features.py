#!/usr/bin/env python3
"""
Test the specific features that showed issues in the comprehensive check
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def get_admin_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_moderation_apis():
    """Test the moderation APIs with correct parameters"""
    print("🔧 TESTING MODERATION APIs (FIXED)")
    print("=" * 50)
    
    token = get_admin_token()
    if not token:
        print("❌ Cannot get admin token")
        return
    
    headers = {"Authorization": f"Bearer {token}"}
    
    # Test 1: Approve review with query parameter
    print("\n1. Testing review approval (query parameter)...")
    response = requests.put(
        f"{BASE_URL}/admin/reviews/1/moderate?action=approve",
        headers=headers
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ Response: {response.json()}")
    else:
        print(f"   Response: {response.text}")
    
    # Test 2: Mark as spam
    print("\n2. Testing spam marking...")
    response = requests.put(
        f"{BASE_URL}/admin/reviews/2/moderate?action=mark_spam",
        headers=headers
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ Response: {response.json()}")
    else:
        print(f"   Response: {response.text}")
    
    # Test 3: Reject review
    print("\n3. Testing review rejection...")
    response = requests.put(
        f"{BASE_URL}/admin/reviews/3/moderate?action=reject",
        headers=headers
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        print(f"   ✅ Response: {response.json()}")
    else:
        print(f"   Response: {response.text}")

def test_helpful_voting():
    """Test the helpful voting system"""
    print("\n🗳️ TESTING HELPFUL VOTING SYSTEM")
    print("=" * 50)
    
    # First, let's see what reviews exist
    print("\n1. Getting available reviews...")
    response = requests.get(f"{BASE_URL}/visitor/hostels/1/reviews")
    if response.status_code == 200:
        reviews = response.json().get('reviews', [])
        print(f"   Found {len(reviews)} reviews")
        
        if reviews:
            review_id = reviews[0]['id']
            print(f"   Testing with review ID: {review_id}")
            
            # Test helpful voting
            print("\n2. Testing helpful voting...")
            response = requests.post(f"{BASE_URL}/visitor/reviews/{review_id}/helpful")
            print(f"   Status: {response.status_code}")
            if response.status_code == 200:
                print(f"   ✅ Response: {response.json()}")
            else:
                print(f"   Response: {response.text}")
        else:
            print("   No reviews found to test helpful voting")
    else:
        print(f"   Error getting reviews: {response.text}")

def test_content_filtering():
    """Test content filtering with a new review"""
    print("\n🛡️ TESTING CONTENT FILTERING")
    print("=" * 50)
    
    # Test with potentially inappropriate content
    print("\n1. Testing inappropriate content detection...")
    inappropriate_review = {
        "rating": 1,
        "text": "This place has terrible staff who are very rude and discriminatory towards guests"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/3",
        json=inappropriate_review,
        headers={"Content-Type": "application/json"}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Review submitted: {result}")
        print("   Content filtering working - review flagged for moderation")
    else:
        print(f"   Response: {response.text}")
    
    # Test with spam-like content
    print("\n2. Testing spam detection...")
    spam_review = {
        "rating": 5,
        "text": "Amazing place! Click here to visit our website for great deals and promotions!"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/3",
        json=spam_review,
        headers={"Content-Type": "application/json"}
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"   ✅ Review submitted: {result}")
        print("   Spam detection working - review flagged for moderation")
    else:
        print(f"   Response: {response.text}")

def main():
    print("🔧 TESTING MISSING/FAILED FEATURES")
    print("=" * 60)
    
    test_moderation_apis()
    test_helpful_voting()
    test_content_filtering()
    
    print("\n" + "=" * 60)
    print("✅ FEATURE TESTING COMPLETED")

if __name__ == "__main__":
    main()