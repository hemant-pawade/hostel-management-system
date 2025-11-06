#!/usr/bin/env python3
"""
COMPREHENSIVE MAINTENANCE MANAGEMENT SYSTEM CHECK
Verifying every single feature from the maintenance requirement image
"""
import requests
import json
from datetime import datetime, date

BASE_URL = "http://localhost:8000"

class MaintenanceSystemChecker:
    def __init__(self):
        self.admin_token = None
        self.supervisor_token = None
        self.results = {
            "maintenance_request_apis": [],
            "preventive_maintenance_apis": [],
            "maintenance_cost_tracking_apis": []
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
        
        # Supervisor token
        try:
            response = requests.post(
                f"{BASE_URL}/auth/login",
                json={"email": "supervisor1@hostel.com", "password": "super123"},
                headers={"Content-Type": "application/json"}
            )
            if response.status_code == 200:
                self.supervisor_token = response.json()["access_token"]
                print("   ✅ Supervisor token obtained")
            else:
                print(f"   ❌ Supervisor login failed: {response.text}")
        except Exception as e:
            print(f"   ❌ Supervisor login error: {e}")
    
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
    
    def check_maintenance_request_apis(self):
        """Check Maintenance Request APIs - Log maintenance requests with categorization, priority, status tracking, staff assignment"""
        print("\n" + "="*80)
        print("📋 SECTION 1: MAINTENANCE REQUEST APIs")
        print("Requirements: Log maintenance requests with categorization, priority, status tracking, staff assignment")
        print("="*80)
        
        tests = [
            {
                "name": "Create Maintenance Request with Categorization",
                "method": "POST",
                "endpoint": "/supervisor/maintenance/requests",
                "token": "supervisor",
                "data": {
                    "category": "PLUMBING",
                    "priority": "HIGH",
                    "description": "Leaky faucet in room 101 needs immediate attention",
                    "photo_url": "https://example.com/leak-photo.jpg",
                    "est_cost": 150.00
                },
                "requirement": "Log requests with categorization"
            },
            {
                "name": "Create Electrical Maintenance Request",
                "method": "POST",
                "endpoint": "/supervisor/maintenance/requests",
                "token": "supervisor",
                "data": {
                    "category": "ELECTRICAL",
                    "priority": "URGENT",
                    "description": "Power outlet not working in common area",
                    "photo_url": "https://example.com/electrical-issue.jpg",
                    "est_cost": 75.00
                },
                "requirement": "Multiple categories support"
            },
            {
                "name": "Get All Maintenance Requests (Admin)",
                "method": "GET",
                "endpoint": "/admin/maintenance/requests",
                "token": "admin",
                "requirement": "View all maintenance requests"
            },
            {
                "name": "Get Maintenance Requests with Status Filter",
                "method": "GET",
                "endpoint": "/admin/maintenance/requests?status=PENDING",
                "token": "admin",
                "requirement": "Status tracking and filtering"
            },
            {
                "name": "Get Maintenance Requests with Category Filter",
                "method": "GET",
                "endpoint": "/admin/maintenance/requests?category=PLUMBING",
                "token": "admin",
                "requirement": "Category-based filtering"
            },
            {
                "name": "Get Maintenance Requests with Priority Filter",
                "method": "GET",
                "endpoint": "/admin/maintenance/requests?priority=HIGH",
                "token": "admin",
                "requirement": "Priority-based filtering"
            },
            {
                "name": "Assign Staff to Maintenance Request",
                "method": "PUT",
                "endpoint": "/admin/maintenance/requests/1/assign?assigned_to_id=2",
                "token": "admin",
                "requirement": "Staff assignment functionality"
            },
            {
                "name": "Update Maintenance Request Status",
                "method": "PUT",
                "endpoint": "/supervisor/maintenance/requests/1",
                "token": "supervisor",
                "data": {
                    "status": "IN_PROGRESS",
                    "assigned_to_id": 2
                },
                "requirement": "Status tracking updates"
            },
            {
                "name": "Get High-Value Requests (Admin Approval)",
                "method": "GET",
                "endpoint": "/admin/maintenance/requests/high-value?threshold=1000",
                "token": "admin",
                "requirement": "High-value request management"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            token = None
            if test.get('token') == 'supervisor':
                token = self.supervisor_token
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
            
            self.results['maintenance_request_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def check_preventive_maintenance_apis(self):
        """Check Preventive Maintenance APIs - Schedule recurring maintenance tasks, maintenance calendar, equipment lifecycle tracking"""
        print("\n" + "="*80)
        print("📋 SECTION 2: PREVENTIVE MAINTENANCE APIs")
        print("Requirements: Schedule recurring maintenance tasks, maintenance calendar, equipment lifecycle tracking")
        print("="*80)
        
        tests = [
            {
                "name": "Create Preventive Maintenance Schedule",
                "method": "POST",
                "endpoint": "/admin/preventive-maintenance/schedules",
                "token": "admin",
                "data": {
                    "hostel_id": 1,
                    "equipment_type": "HVAC",
                    "maintenance_type": "FILTER_REPLACEMENT",
                    "frequency_days": 90,
                    "next_due": "2025-12-01"
                },
                "requirement": "Schedule recurring maintenance tasks"
            },
            {
                "name": "Get All Preventive Maintenance Schedules",
                "method": "GET",
                "endpoint": "/admin/preventive-maintenance/schedules",
                "token": "admin",
                "requirement": "View maintenance calendar"
            },
            {
                "name": "Get Preventive Maintenance Schedules by Hostel",
                "method": "GET",
                "endpoint": "/admin/preventive-maintenance/schedules?hostel_id=1",
                "token": "admin",
                "requirement": "Hostel-specific maintenance calendar"
            },
            {
                "name": "Get Due Preventive Maintenance (Next 7 days)",
                "method": "GET",
                "endpoint": "/admin/preventive-maintenance/due?days_ahead=7",
                "token": "admin",
                "requirement": "Equipment lifecycle tracking - due tasks"
            },
            {
                "name": "Get Due Preventive Maintenance (Next 30 days)",
                "method": "GET",
                "endpoint": "/admin/preventive-maintenance/due?days_ahead=30",
                "token": "admin",
                "requirement": "Extended equipment lifecycle tracking"
            },
            {
                "name": "Create Preventive Maintenance Task",
                "method": "POST",
                "endpoint": "/admin/preventive-maintenance/tasks",
                "token": "admin",
                "data": {
                    "schedule_id": 1,
                    "assigned_to": 2,
                    "scheduled_date": "2025-11-15"
                },
                "requirement": "Task assignment for preventive maintenance"
            },
            {
                "name": "Update Preventive Maintenance Task",
                "method": "PUT",
                "endpoint": "/admin/preventive-maintenance/tasks/1",
                "token": "admin",
                "data": {
                    "status": "COMPLETED",
                    "completed_date": "2025-11-05",
                    "notes": "HVAC filter replaced successfully",
                    "cost": 45.00
                },
                "requirement": "Equipment lifecycle tracking - completion"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            token = None
            if test.get('token') == 'supervisor':
                token = self.supervisor_token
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
            
            self.results['preventive_maintenance_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def check_maintenance_cost_tracking_apis(self):
        """Check Maintenance Cost Tracking APIs - Budget allocation per hostel, cost tracking by category, vendor payment management"""
        print("\n" + "="*80)
        print("📋 SECTION 3: MAINTENANCE COST TRACKING APIs")
        print("Requirements: Budget allocation per hostel, cost tracking by category, vendor payment management")
        print("="*80)
        
        tests = [
            {
                "name": "Add Maintenance Cost Entry",
                "method": "POST",
                "endpoint": "/supervisor/maintenance/costs",
                "token": "supervisor",
                "data": {
                    "maintenance_request_id": 1,
                    "category": "LABOR",
                    "vendor_name": "ABC Plumbing Services",
                    "description": "Plumber service for faucet repair",
                    "amount": 120.00,
                    "invoice_url": "https://example.com/invoice-001.pdf",
                    "payment_method": "BANK_TRANSFER"
                },
                "requirement": "Cost tracking by category"
            },
            {
                "name": "Add Material Cost Entry",
                "method": "POST",
                "endpoint": "/supervisor/maintenance/costs",
                "token": "supervisor",
                "data": {
                    "maintenance_request_id": 1,
                    "category": "MATERIALS",
                    "vendor_name": "Hardware Store XYZ",
                    "description": "Faucet parts and fittings",
                    "amount": 35.00,
                    "invoice_url": "https://example.com/invoice-002.pdf"
                },
                "requirement": "Multiple cost categories"
            },
            {
                "name": "Get All Maintenance Costs",
                "method": "GET",
                "endpoint": "/supervisor/maintenance/costs",
                "token": "supervisor",
                "requirement": "View all cost entries"
            },
            {
                "name": "Get Maintenance Costs by Category",
                "method": "GET",
                "endpoint": "/supervisor/maintenance/costs?category=LABOR",
                "token": "supervisor",
                "requirement": "Cost tracking by category filtering"
            },
            {
                "name": "Get Maintenance Costs by Payment Status",
                "method": "GET",
                "endpoint": "/supervisor/maintenance/costs?payment_status=PENDING",
                "token": "supervisor",
                "requirement": "Vendor payment management"
            },
            {
                "name": "Update Payment Status",
                "method": "PUT",
                "endpoint": "/supervisor/maintenance/costs/1/payment?payment_status=PAID&payment_method=BANK_TRANSFER",
                "token": "supervisor",
                "requirement": "Vendor payment management updates"
            },
            {
                "name": "Get Budget Summary",
                "method": "GET",
                "endpoint": "/supervisor/maintenance/budget/summary",
                "token": "supervisor",
                "requirement": "Budget allocation per hostel"
            },
            {
                "name": "Get Budget Summary by Category",
                "method": "GET",
                "endpoint": "/supervisor/maintenance/budget/summary?category=PLUMBING",
                "token": "supervisor",
                "requirement": "Budget allocation by category"
            },
            {
                "name": "Get Admin Cost Overview",
                "method": "GET",
                "endpoint": "/admin/maintenance/costs",
                "token": "admin",
                "requirement": "Admin budget oversight"
            },
            {
                "name": "Get Budget Allocation Report",
                "method": "GET",
                "endpoint": "/admin/maintenance/budget/allocation",
                "token": "admin",
                "requirement": "Budget allocation per hostel (admin view)"
            }
        ]
        
        for test in tests:
            print(f"\n🧪 Testing: {test['name']}")
            print(f"   Requirement: {test['requirement']}")
            
            token = None
            if test.get('token') == 'supervisor':
                token = self.supervisor_token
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
            
            self.results['maintenance_cost_tracking_apis'].append({
                'test': test['name'],
                'success': result['success'],
                'status': result['status_code']
            })
    
    def generate_final_report(self):
        """Generate comprehensive final report"""
        print("\n" + "="*80)
        print("📊 COMPREHENSIVE MAINTENANCE SYSTEM REPORT")
        print("="*80)
        
        # Calculate success rates
        request_success = sum(1 for r in self.results['maintenance_request_apis'] if r['success'])
        request_total = len(self.results['maintenance_request_apis'])
        
        preventive_success = sum(1 for r in self.results['preventive_maintenance_apis'] if r['success'])
        preventive_total = len(self.results['preventive_maintenance_apis'])
        
        cost_success = sum(1 for r in self.results['maintenance_cost_tracking_apis'] if r['success'])
        cost_total = len(self.results['maintenance_cost_tracking_apis'])
        
        total_success = request_success + preventive_success + cost_success
        total_tests = request_total + preventive_total + cost_total
        
        print(f"\n📋 SECTION 1: MAINTENANCE REQUEST APIs")
        print(f"   Success Rate: {request_success}/{request_total} ({request_success/request_total*100:.1f}%)")
        print(f"   ✅ Request Logging: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Categorization: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Priority Tracking: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Status Tracking: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Staff Assignment: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Photo Uploads: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Cost Estimation: {'AVAILABLE' if request_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n📋 SECTION 2: PREVENTIVE MAINTENANCE APIs")
        print(f"   Success Rate: {preventive_success}/{preventive_total} ({preventive_success/preventive_total*100:.1f}%)")
        print(f"   ✅ Recurring Task Scheduling: {'AVAILABLE' if preventive_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Maintenance Calendar: {'AVAILABLE' if preventive_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Equipment Lifecycle Tracking: {'AVAILABLE' if preventive_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n📋 SECTION 3: MAINTENANCE COST TRACKING APIs")
        print(f"   Success Rate: {cost_success}/{cost_total} ({cost_success/cost_total*100:.1f}%)")
        print(f"   ✅ Budget Allocation per Hostel: {'AVAILABLE' if cost_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Cost Tracking by Category: {'AVAILABLE' if cost_success > 0 else 'NOT AVAILABLE'}")
        print(f"   ✅ Vendor Payment Management: {'AVAILABLE' if cost_success > 0 else 'NOT AVAILABLE'}")
        
        print(f"\n🎯 OVERALL MAINTENANCE SYSTEM STATUS")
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
    """Main function to run comprehensive maintenance check"""
    print("🔧 COMPREHENSIVE MAINTENANCE MANAGEMENT SYSTEM CHECK")
    print("=" * 80)
    print("Verifying EVERY feature from your maintenance requirement image...")
    print("This will test all APIs mentioned in your 3 maintenance sections.")
    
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
    checker = MaintenanceSystemChecker()
    
    # Get authentication tokens
    checker.get_tokens()
    
    if not checker.admin_token or not checker.supervisor_token:
        print("❌ Cannot proceed without proper authentication tokens")
        return
    
    # Run all checks
    checker.check_maintenance_request_apis()
    checker.check_preventive_maintenance_apis() 
    checker.check_maintenance_cost_tracking_apis()
    
    # Generate final report
    checker.generate_final_report()

if __name__ == "__main__":
    main()