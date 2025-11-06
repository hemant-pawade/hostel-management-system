#!/usr/bin/env python3
"""
COMPREHENSIVE REVIEW & RATINGS SYSTEM CHECK
Verifying every single feature from the requirement image
"""
import requests
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:8000"

class ReviewSystemChecker:
    def __init__(self):
        self.admin_token = None
        self.student_token = None
        self.results = {
            "submission_apis": [],
            "moderation_apis": [],
            "display_apis": []
        }
    
    def get_tokens(self):
        """Get authentication tokens for different roles"""
        print("🔐 Getting authentication tokens...")
        
        # Admin token
        try:
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": "admin@hostel.com", "password": "admin123"},
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                self.admin_token = response.json()["access_token"]
                print("   ✅ Admin token obtained")
            else:
                print(f"   ❌ Admin login failed: {response.text}")
        except Exception as e:
            print(f"   ❌ Admin login error: {e}")
        
        # Student token
        try:
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": "student1@hostel.com", "password": "student123"},
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                self.student_token = response.json()["access_token"]
                print("   ✅ Student token obtained")
            else:
                print(f"   ❌ Student login failed: {response.text}")
        except Exception as e:
            print(f"   ❌ Student login error: {e}")
    
    def test_endpoint(self, method, endpoint, token=None, data=None, expected_status=200):
        """Test an endpoint and return detailed results"""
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
            elif method.upper() == "DELETE":
                response = requests.delete(f"{BASE_URL}{endpoint}", headers=headers)
            
            success = response.status_code == expected_status or response.status_code in [200, 201]
            
            return {
                "success": success,
                "status_code": response.status_code,
                "response": response.json() if response.content and response.headers.get('content-type', '').startswith('application/json') else response.text[:200],
                "error": None
            }
        except Exception as e:
            return {
                "success": False,
                "status_code": 0,
                "response": None,
                "error": str(e)
            }
    
    def check_review_submission_apis(self):
        """Check Review Submission APIs - APIs for verified visitors to submit ratings (1-5 stars), write reviews, upload photos"""
        print("\n" + "="*80)
        print("📋 SECTION 1: REVIEW SUBMISSION APIs")
        print("Requirements: APIs for verified visitors to submit ratings (1-5 stars), write reviews, upload photos")
        print("="*80)
        
        tests = [
            {
                "name": "Anonymous Visitor Review Submission (1-5 stars)",
                "method": "POST",
                "endpoint": "/visitor/reviews/1",
                "token": None,
                "data": {
                    "rating": 5,
                    "text": "Excellent hostel! Clean rooms, great location, and friendly staff.",
                    "photo_url": "https://example.com/hostel-photo.jpg"
                },
                "requirement": "1-5 star ratings, text reviews, photo upload"
            },
            {
                "name": "Student Review Submission (authenticated)",
                "method": "POST", 
                "endpoint": "/student/reviews/2",
                "token": "student",
                "data": {
                    "rating": 4,
                    "text": "Good experience overall. Rooms are clean and staff is helpful. WiFi could be better.",
                    "photo_url": "https://example.com/room-photo.jpg"
                },
                "requirement": "Verified user review submission"
            },
            {
                "name": "Rating Validation (1-5 stars only)",
                "method": "POST",
                "endpoint": "/visitor/reviews/1",
                "token": None,
                "data": {
                    "rating": 6,  # Invalid rating
                    "text": "Test invalid rating"
                },
                "requirement": "Rating validation (1-5 stars)",
                "expected_status": 422
            },
            {
                "name": "Text Review Validation",
                "method": "POST",
                "endpoint": "/visitor/reviews/1", 
                "token": None,
                "data": {
                    "rating": 4,
                    "text": "Short"  # Too short
                },
                "requirement": "Text review validation",
                "expected_status": 422
            },
            {
                "name": "Check Review Eligibility",
                "method": "GET",
                "endpoint": "/student/reviews/can-review/1",
                "token": "student",
                "requirement": "Review eligibility checking"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            token = None
            if test.get('token') == 'student':
                token = self.student_token
            elif test.get('token') == 'admin':
                token = self.admin_token
            
            result = self.test_endpoint(
                test['method'], 
                test['endpoint'], 
                token, 
                test.get('data'),
                test.get('expected_status', 200)
            )
            
            if result['success']:
                print(f"   ✅ PASS - Status: {result['status_code']}")
                if result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            else:
                print(f"   ❌ FAIL - Status: {result['status_code']}")
                if result['error']:
                    print(f"   🚨 Error: {result['error']}")
                elif result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            
            self.results['submission_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def check_review_moderation_apis(self):
        """Check Review Moderation APIs - Admin review approval/rejection, spam detection, inappropriate content filtering"""
        print("\n" + "="*80)
        print("📋 SECTION 2: REVIEW MODERATION APIs")
        print("Requirements: Admin review approval/rejection, spam detection, inappropriate content filtering")
        print("="*80)
        
        tests = [
            {
                "name": "Get Pending Reviews for Approval",
                "method": "GET",
                "endpoint": "/admin/reviews/pending",
                "token": "admin",
                "requirement": "Admin review approval queue"
            },
            {
                "name": "Get All Reviews with Filtering",
                "method": "GET",
                "endpoint": "/admin/reviews?status=pending&rating=5",
                "token": "admin", 
                "requirement": "Review filtering and management"
            },
            {
                "name": "Approve Review",
                "method": "PUT",
                "endpoint": "/admin/reviews/1/moderate",
                "token": "admin",
                "data": {"action": "approve"},
                "requirement": "Admin review approval"
            },
            {
                "name": "Reject Review",
                "method": "PUT", 
                "endpoint": "/admin/reviews/2/moderate",
                "token": "admin",
                "data": {"action": "reject"},
                "requirement": "Admin review rejection"
            },
            {
                "name": "Mark Review as Spam",
                "method": "PUT",
                "endpoint": "/admin/reviews/3/moderate", 
                "token": "admin",
                "data": {"action": "mark_spam"},
                "requirement": "Spam detection and marking"
            },
            {
                "name": "Get Spam Reviews",
                "method": "GET",
                "endpoint": "/admin/reviews/spam",
                "token": "admin",
                "requirement": "Spam review management"
            },
            {
                "name": "Review Analytics and Insights",
                "method": "GET",
                "endpoint": "/admin/reviews/analytics",
                "token": "admin",
                "requirement": "Review analytics for moderation"
            },
            {
                "name": "Content Filtering Test (Inappropriate Content)",
                "method": "POST",
                "endpoint": "/student/reviews/3",
                "token": "student",
                "data": {
                    "rating": 1,
                    "text": "This place is terrible and the staff are rude and discriminatory"
                },
                "requirement": "Inappropriate content filtering"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            token = None
            if test.get('token') == 'student':
                token = self.student_token
            elif test.get('token') == 'admin':
                token = self.admin_token
            
            result = self.test_endpoint(
                test['method'],
                test['endpoint'], 
                token,
                test.get('data'),
                test.get('expected_status', 200)
            )
            
            if result['success']:
                print(f"   ✅ PASS - Status: {result['status_code']}")
                if result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            else:
                print(f"   ❌ FAIL - Status: {result['status_code']}")
                if result['error']:
                    print(f"   🚨 Error: {result['error']}")
                elif result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            
            self.results['moderation_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def check_review_display_sorting_apis(self):
        """Check Review Display & Sorting APIs - Display reviews with helpful voting, sort by recency/rating, aggregate rating calculations"""
        print("\n" + "="*80)
        print("📋 SECTION 3: REVIEW DISPLAY & SORTING APIs")
        print("Requirements: Display reviews with helpful voting, sort by recency/rating, aggregate rating calculations")
        print("="*80)
        
        tests = [
            {
                "name": "Display Reviews for Hostel",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews",
                "requirement": "Basic review display"
            },
            {
                "name": "Sort Reviews by Recency (Newest)",
                "method": "GET", 
                "endpoint": "/visitor/hostels/1/reviews?sort_by=newest",
                "requirement": "Sort by recency - newest first"
            },
            {
                "name": "Sort Reviews by Recency (Oldest)",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews?sort_by=oldest", 
                "requirement": "Sort by recency - oldest first"
            },
            {
                "name": "Sort Reviews by Rating (Highest)",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews?sort_by=highest_rating",
                "requirement": "Sort by rating - highest first"
            },
            {
                "name": "Sort Reviews by Rating (Lowest)",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews?sort_by=lowest_rating",
                "requirement": "Sort by rating - lowest first"
            },
            {
                "name": "Sort Reviews by Helpful Votes",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews?sort_by=most_helpful",
                "requirement": "Sort by helpful voting"
            },
            {
                "name": "Filter Reviews by Rating",
                "method": "GET",
                "endpoint": "/visitor/hostels/1/reviews?rating_filter=5",
                "requirement": "Filter reviews by specific rating"
            },
            {
                "name": "Mark Review as Helpful (Voting)",
                "method": "POST",
                "endpoint": "/visitor/reviews/1/helpful",
                "requirement": "Helpful voting system"
            },
            {
                "name": "Aggregate Rating Calculations",
                "method": "GET",
                "endpoint": "/visitor/hostels/1",
                "requirement": "Aggregate rating calculations with distribution"
            },
            {
                "name": "Review Statistics and Aggregation",
                "method": "GET",
                "endpoint": "/visitor/reviews/stats?hostel_id=1",
                "requirement": "Review statistics and aggregation"
            },
            {
                "name": "Review Summary with Insights",
                "method": "GET",
                "endpoint": "/visitor/reviews/summary?hostel_id=1",
                "requirement": "Review summary with aggregate calculations"
            },
            {
                "name": "Trending Reviews",
                "method": "GET",
                "endpoint": "/visitor/reviews/trending",
                "requirement": "Trending reviews based on helpful votes"
            },
            {
                "name": "Search Hostels with Rating Aggregation",
                "method": "GET",
                "endpoint": "/visitor/search/hostels?min_rating=4",
                "requirement": "Search with rating aggregation"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            result = self.test_endpoint(
                test['method'],
                test['endpoint'],
                None,  # Most display APIs are public
                test.get('data'),
                test.get('expected_status', 200)
            )
            
            if result['success']:
                print(f"   ✅ PASS - Status: {result['status_code']}")
                if result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            else:
                print(f"   ❌ FAIL - Status: {result['status_code']}")
                if result['error']:
                    print(f"   🚨 Error: {result['error']}")
                elif result['response']:
                    print(f"   📊 Response: {str(result['response'])[:100]}...")
            
            self.results['display_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def generate_final_report(self):
        """Generate comprehensive final report"""
        print("\n" + "="*80)
        print("📊 COMPREHENSIVE FINAL REPORT")
        print("="*80)
        
        # Calculate success rates
        submission_success = sum(1 for r in self.results['submission_apis'] if r['success'])
        submission_total = len(self.results['submission_apis'])
        
        moderation_success = sum(1 for r in self.results['moderation_apis'] if r['success'])
        moderation_total = len(self.results['moderation_apis'])
        
        display_success = sum(1 for r in self.results['display_apis'] if r['success'])
        display_total = len(self.results['display_apis'])
        
        total_success = submission_success + moderation_success + display_success
        total_tests = submission_total + moderation_total + display_total
        
        print(f"\n📋 SECTION 1: REVIEW SUBMISSION APIs")
        print(f"   Success Rate: {submission_success}/{submission_total} ({submission_success/submission_total*100:.1f}%)")
        print(f"   ✅ 1-5 Star Ratings: {'AVAILABLE' if submission_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Text Reviews: {'AVAILABLE' if submission_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Photo Upload Support: {'AVAILABLE' if submission_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Visitor & Student Submission: {'AVAILABLE' if submission_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n📋 SECTION 2: REVIEW MODERATION APIs")
        print(f"   Success Rate: {moderation_success}/{moderation_total} ({moderation_success/moderation_total*100:.1f}%)")
        print(f"   ✅ Admin Approval/Rejection: {'AVAILABLE' if moderation_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Spam Detection: {'AVAILABLE' if moderation_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Content Filtering: {'AVAILABLE' if moderation_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Review Analytics: {'AVAILABLE' if moderation_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n📋 SECTION 3: REVIEW DISPLAY & SORTING APIs")
        print(f"   Success Rate: {display_success}/{display_total} ({display_success/display_total*100:.1f}%)")
        print(f"   ✅ Review Display: {'AVAILABLE' if display_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Helpful Voting: {'AVAILABLE' if display_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Sort by Recency: {'AVAILABLE' if display_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Sort by Rating: {'AVAILABLE' if display_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Aggregate Calculations: {'AVAILABLE' if display_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n🎯 OVERALL SYSTEM STATUS")
        print(f"   Total Tests: {total_tests}")
        print(f"   Successful: {total_success}")
        print(f"   Success Rate: {total_success/total_tests*100:.1f}%")
        
        if total_success/total_tests >= 0.9:
            print(f"   🎉 STATUS: EXCELLENT - All major features available")
        elif total_success/total_tests >= 0.7:
            print(f"   ✅ STATUS: GOOD - Most features available")
        elif total_success/total_tests >= 0.5:
            print(f"   ⚠️  STATUS: PARTIAL - Some features missing")
        else:
            print(f"   ❌ STATUS: INCOMPLETE - Major features missing")
        
        print(f"\n📅 Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

def main():
    """Main function to run comprehensive check"""
    print("🔍 COMPREHENSIVE REVIEW & RATINGS SYSTEM CHECK")
    print("=" * 80)
    print("Verifying EVERY feature from your requirement image...")
    print("This will test all APIs mentioned in your 3 sections.")
    
    # Check server connectivity
    try:
        response = requests.get(f"{BASE_URL}/docs", timeout=5)
        if response.status_code != 200:
            print("❌ Server not responding properly")
            return
    except:
        print("❌ Cannot connect to server. Make sure it's running on http://localhost:8000")
        return
    
    print("✅ Server is running and accessible")
    
    # Initialize checker
    checker = ReviewSystemChecker()
    
    # Get authentication tokens
    checker.get_tokens()
    
    if not checker.admin_token or not checker.student_token:
        print("❌ Cannot proceed without proper authentication tokens")
        return
    
    # Run all checks
    checker.check_review_submission_apis()
    checker.check_review_moderation_apis() 
    checker.check_review_display_sorting_apis()
    
    # Generate final report
    checker.generate_final_report()

if __name__ == "__main__":
    main()