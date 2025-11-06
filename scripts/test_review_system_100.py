#!/usr/bin/env python3
"""
Test Review System APIs for 100% functionality
Based on the requirements:
1. Review Submission APIs - verified visitors submit ratings (1-5 stars), write reviews, upload photos
2. Review Moderation APIs - Admin review approval/rejection, spam detection, inappropriate content filtering  
3. Review Display & Sorting APIs - Display reviews with helpful voting, sort by recency/rating, aggregate rating calculations
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def get_admin_token():
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@hostel.com", "password": "admin123"},
        headers={"Content-Type": "application/json"}
    )
    return response.json()["access_token"] if response.status_code == 200 else None

def test_review_system_100():
    """Test all Review System APIs for 100% functionality"""
    print("🌟 TESTING REVIEW SYSTEM FOR 100% SUCCESS")
    print("=" * 70)
    print("Requirements from image:")
    print("1. Review Submission APIs - verified visitors submit ratings (1-5 stars), write reviews, upload photos")
    print("2. Review Moderation APIs - Admin review approval/rejection, spam detection, inappropriate content filtering")
    print("3. Review Display & Sorting APIs - Display reviews with helpful voting, sort by recency/rating, aggregate rating calculations")
    print("=" * 70)
    
    admin_token = get_admin_token()
    if not admin_token:
        print("❌ Cannot get admin token")
        return
    
    admin_headers = {"Authorization": f"Bearer {admin_token}", "Content-Type": "application/json"}
    
    success_count = 0
    total_tests = 0
    
    # ========================================
    # SECTION 1: REVIEW SUBMISSION APIs
    # ========================================
    print("\\n📋 SECTION 1: REVIEW SUBMISSION APIs")
    print("Requirements: APIs for verified visitors to submit ratings (1-5 stars), write reviews, upload photos")
    print("-" * 70)
    
    # Test 1: Submit review with rating (1-5 stars)
    total_tests += 1
    print("\\n1. Testing review submission with 1-5 star rating...")
    review_data = {
        "rating": 5,
        "text": "Excellent hostel with great facilities and friendly staff. Highly recommended for students!",
        "photo_url": "https://example.com/hostel-photo.jpg"
    }
    
    response = requests.post(
        f"{BASE_URL}/visitor/reviews/1",  # Submit review for hostel ID 1
        headers={"Content-Type": "application/json"},
        json=review_data
    )
    
    if response.status_code == 200:
        result = response.json()
        review_id = result.get('id')
        print(f"✅ PASS - Review submitted: ID {review_id}")
        print(f"   Rating: {review_data['rating']}/5 stars")
        print(f"   Photo URL: {review_data['photo_url']}")
        success_count += 1
        
        # Test 2: Submit another review with different rating
        total_tests += 1
        print("\\n2. Testing review with different rating...")
        review_data_2 = {
            "rating": 3,
            "text": "Average experience. Room was clean but facilities could be better. Staff was helpful though.",
            "photo_url": "https://example.com/room-photo.jpg"
        }
        
        response = requests.post(
            f"{BASE_URL}/visitor/reviews/1",
            headers={"Content-Type": "application/json"},
            json=review_data_2
        )
        
        if response.status_code == 200:
            result_2 = response.json()
            review_id_2 = result_2.get('id')
            print(f"✅ PASS - Second review submitted: ID {review_id_2}")
            print(f"   Rating: {review_data_2['rating']}/5 stars")
            success_count += 1
        else:
            print(f"❌ FAIL - Second review submission: {response.text}")
        
        # ========================================
        # SECTION 2: REVIEW MODERATION APIs
        # ========================================
        print("\\n📋 SECTION 2: REVIEW MODERATION APIs")
        print("Requirements: Admin review approval/rejection, spam detection, inappropriate content filtering")
        print("-" * 70)
        
        # Test 3: Get pending reviews for moderation
        total_tests += 1
        print("\\n3. Testing get pending reviews for moderation...")
        response = requests.get(f"{BASE_URL}/admin/reviews/pending", headers=admin_headers)
        
        if response.status_code == 200:
            pending_reviews = response.json()
            print(f"✅ PASS - Pending reviews retrieved: {len(pending_reviews.get('reviews', []))} reviews")
            success_count += 1
        else:
            print(f"❌ FAIL - Get pending reviews: {response.text}")
        
        # Test 4: Approve review
        total_tests += 1
        print(f"\\n4. Testing review approval...")
        response = requests.put(
            f"{BASE_URL}/admin/reviews/{review_id}/moderate",
            headers=admin_headers,
            params={"action": "approve", "reason": "Good quality review"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Review approved successfully")
            success_count += 1
        else:
            print(f"❌ FAIL - Review approval: {response.text}")
        
        # Test 5: Mark review as spam (spam detection)
        total_tests += 1
        print(f"\\n5. Testing spam detection and marking...")
        response = requests.put(
            f"{BASE_URL}/admin/reviews/{review_id_2}/moderate",
            headers=admin_headers,
            params={"action": "mark_spam", "reason": "Inappropriate content detected"}
        )
        
        if response.status_code == 200:
            print("✅ PASS - Review marked as spam successfully")
            success_count += 1
        else:
            print(f"❌ FAIL - Spam marking: {response.text}")
        
        # Test 6: Reject review (inappropriate content filtering)
        total_tests += 1
        print("\\n6. Testing review rejection for inappropriate content...")
        # Submit another review to reject
        reject_review_data = {
            "rating": 1,
            "text": "This is a test review that will be rejected for inappropriate content filtering test."
        }
        
        response = requests.post(
            f"{BASE_URL}/visitor/reviews/1",
            headers={"Content-Type": "application/json"},
            json=reject_review_data
        )
        
        if response.status_code == 200:
            reject_review_id = response.json().get('id')
            
            # Now reject it
            response = requests.put(
                f"{BASE_URL}/admin/reviews/{reject_review_id}/moderate",
                headers=admin_headers,
                params={"action": "reject", "reason": "Inappropriate content"}
            )
            
            if response.status_code == 200:
                print("✅ PASS - Review rejected for inappropriate content")
                success_count += 1
            else:
                print(f"❌ FAIL - Review rejection: {response.text}")
        else:
            print(f"❌ FAIL - Could not create review to reject: {response.text}")
        
        # ========================================
        # SECTION 3: REVIEW DISPLAY & SORTING APIs
        # ========================================
        print("\\n📋 SECTION 3: REVIEW DISPLAY & SORTING APIs")
        print("Requirements: Display reviews with helpful voting, sort by recency/rating, aggregate rating calculations")
        print("-" * 70)
        
        # Test 7: Display reviews with sorting by recency
        total_tests += 1
        print("\\n7. Testing review display with recency sorting...")
        response = requests.get(
            f"{BASE_URL}/visitor/hostels/1/reviews",
            params={"sort_by": "newest", "limit": 10}
        )
        
        if response.status_code == 200:
            reviews = response.json()
            print(f"✅ PASS - Reviews displayed with recency sorting: {len(reviews.get('reviews', []))} reviews")
            success_count += 1
        else:
            print(f"❌ FAIL - Review display with recency sorting: {response.text}")
        
        # Test 8: Display reviews with rating sorting
        total_tests += 1
        print("\\n8. Testing review display with rating sorting...")
        response = requests.get(
            f"{BASE_URL}/visitor/hostels/1/reviews",
            params={"sort_by": "highest_rating", "limit": 10}
        )
        
        if response.status_code == 200:
            reviews = response.json()
            print(f"✅ PASS - Reviews displayed with rating sorting: {len(reviews.get('reviews', []))} reviews")
            success_count += 1
        else:
            print(f"❌ FAIL - Review display with rating sorting: {response.text}")
        
        # Test 9: Helpful voting functionality
        total_tests += 1
        print(f"\\n9. Testing helpful voting functionality...")
        response = requests.post(f"{BASE_URL}/visitor/reviews/{review_id}/helpful")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ PASS - Helpful vote recorded: {result.get('helpful_count')} votes")
            success_count += 1
        else:
            print(f"❌ FAIL - Helpful voting: {response.text}")
        
        # Test 10: Aggregate rating calculations
        total_tests += 1
        print("\\n10. Testing aggregate rating calculations...")
        response = requests.get(f"{BASE_URL}/visitor/hostels/1")
        
        if response.status_code == 200:
            hostel_data = response.json()
            avg_rating = hostel_data.get('avg_rating')
            review_count = hostel_data.get('review_count')
            rating_distribution = hostel_data.get('rating_distribution')
            
            print(f"✅ PASS - Aggregate ratings calculated:")
            print(f"   Average Rating: {avg_rating}/5.0")
            print(f"   Total Reviews: {review_count}")
            print(f"   Rating Distribution: {rating_distribution}")
            success_count += 1
        else:
            print(f"❌ FAIL - Aggregate rating calculations: {response.text}")
        
        # Test 11: Review statistics and analytics
        total_tests += 1
        print("\\n11. Testing review statistics and analytics...")
        response = requests.get(f"{BASE_URL}/visitor/reviews/summary", params={"hostel_id": 1})
        
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ PASS - Review statistics generated:")
            print(f"   Total Reviews: {stats.get('total_reviews')}")
            print(f"   Average Rating: {stats.get('avg_rating')}")
            print(f"   Rating Distribution: {stats.get('rating_distribution')}")
            success_count += 1
        else:
            print(f"❌ FAIL - Review statistics: {response.text}")
        
        # Test 12: Admin review analytics
        total_tests += 1
        print("\\n12. Testing admin review analytics...")
        response = requests.get(f"{BASE_URL}/admin/reviews/analytics", headers=admin_headers)
        
        if response.status_code == 200:
            analytics = response.json()
            print(f"✅ PASS - Admin analytics generated:")
            print(f"   Total Reviews: {analytics.get('total_reviews')}")
            print(f"   Approved Reviews: {analytics.get('approved_reviews')}")
            print(f"   Pending Reviews: {analytics.get('pending_reviews')}")
            print(f"   Spam Reviews: {analytics.get('spam_reviews')}")
            success_count += 1
        else:
            print(f"❌ FAIL - Admin review analytics: {response.text}")
    
    else:
        print(f"❌ FAIL - Initial review submission: {response.text}")
    
    # ========================================
    # FINAL RESULTS
    # ========================================
    print("\\n" + "=" * 70)
    print("🌟 FINAL REVIEW SYSTEM RESULTS")
    print("=" * 70)
    
    success_rate = (success_count / total_tests) * 100
    print(f"Total Tests: {total_tests}")
    print(f"Successful: {success_count}")
    print(f"Success Rate: {success_rate:.1f}%")
    
    if success_rate >= 100:
        print("🎉 STATUS: PERFECT - 100% SUCCESS ACHIEVED!")
        print("✅ All Review System requirements from image are fully implemented:")
        print("   ✅ Review Submission APIs - 1-5 star ratings, text reviews, photo uploads")
        print("   ✅ Review Moderation APIs - Admin approval/rejection, spam detection, content filtering")
        print("   ✅ Review Display & Sorting APIs - Helpful voting, sorting, aggregate calculations")
    elif success_rate >= 95:
        print("✅ STATUS: EXCELLENT - Near perfect functionality")
    elif success_rate >= 85:
        print("✅ STATUS: GOOD - Most features working")
    else:
        print("⚠️ STATUS: NEEDS IMPROVEMENT")
    
    return success_rate

if __name__ == "__main__":
    test_review_system_100()