#!/usr/bin/env python3
"""
Backend API Testing Script for JalwaGamesZone Clone
Tests all backend API endpoints with proper data validation
"""

import requests
import json
import sys
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://jalwa-remix.preview.emergentagent.com')
API_BASE = f"{BACKEND_URL}/api"

class BackendTester:
    def __init__(self):
        self.passed_tests = 0
        self.failed_tests = 0
        self.test_results = []
        
    def log_test(self, test_name, success, message, response_data=None):
        """Log test results"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status}: {test_name}")
        if message:
            print(f"   {message}")
        if response_data and success:
            print(f"   Response: {json.dumps(response_data, indent=2, default=str)}")
        print()
        
        self.test_results.append({
            'test': test_name,
            'success': success,
            'message': message,
            'response': response_data
        })
        
        if success:
            self.passed_tests += 1
        else:
            self.failed_tests += 1
    
    def test_hello_world(self):
        """Test GET /api/ - should return hello world message"""
        try:
            response = requests.get(f"{API_BASE}/", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "Hello World" in data["message"]:
                    self.log_test("GET /api/ - Hello World", True, 
                                "Successfully returned hello world message", data)
                else:
                    self.log_test("GET /api/ - Hello World", False, 
                                f"Unexpected response format: {data}")
            else:
                self.log_test("GET /api/ - Hello World", False, 
                            f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            self.log_test("GET /api/ - Hello World", False, f"Request failed: {str(e)}")
    
    def test_contact_submission(self):
        """Test POST /api/contact with contact form data"""
        contact_data = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "message": "This is a test message for the contact form functionality."
        }
        
        try:
            response = requests.post(f"{API_BASE}/contact", 
                                   json=contact_data, 
                                   timeout=10,
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                data = response.json()
                # Validate response structure
                required_fields = ['id', 'name', 'email', 'message', 'created_at']
                if all(field in data for field in required_fields):
                    if (data['name'] == contact_data['name'] and 
                        data['email'] == contact_data['email'] and 
                        data['message'] == contact_data['message']):
                        self.log_test("POST /api/contact - Submit Contact", True,
                                    "Contact submission successful with correct data", data)
                    else:
                        self.log_test("POST /api/contact - Submit Contact", False,
                                    "Response data doesn't match submitted data")
                else:
                    self.log_test("POST /api/contact - Submit Contact", False,
                                f"Missing required fields in response: {data}")
            else:
                self.log_test("POST /api/contact - Submit Contact", False,
                            f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            self.log_test("POST /api/contact - Submit Contact", False, f"Request failed: {str(e)}")
    
    def test_get_contacts(self):
        """Test GET /api/contacts - should return list of contact submissions"""
        try:
            response = requests.get(f"{API_BASE}/contacts", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    if len(data) > 0:
                        # Validate structure of first contact
                        contact = data[0]
                        required_fields = ['id', 'name', 'email', 'message', 'created_at']
                        if all(field in contact for field in required_fields):
                            self.log_test("GET /api/contacts - List Contacts", True,
                                        f"Successfully retrieved {len(data)} contact(s)", 
                                        {"count": len(data), "sample": data[0] if data else None})
                        else:
                            self.log_test("GET /api/contacts - List Contacts", False,
                                        f"Contact missing required fields: {contact}")
                    else:
                        self.log_test("GET /api/contacts - List Contacts", True,
                                    "Successfully retrieved empty contact list", {"count": 0})
                else:
                    self.log_test("GET /api/contacts - List Contacts", False,
                                f"Expected list, got: {type(data)}")
            else:
                self.log_test("GET /api/contacts - List Contacts", False,
                            f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            self.log_test("GET /api/contacts - List Contacts", False, f"Request failed: {str(e)}")
    
    def test_analytics_visit(self):
        """Test POST /api/analytics/visit with visit tracking data"""
        visit_data = {
            "page": "/",
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        
        try:
            response = requests.post(f"{API_BASE}/analytics/visit", 
                                   json=visit_data, 
                                   timeout=10,
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                data = response.json()
                required_fields = ['id', 'page', 'user_agent', 'timestamp']
                if all(field in data for field in required_fields):
                    if (data['page'] == visit_data['page'] and 
                        data['user_agent'] == visit_data['user_agent']):
                        self.log_test("POST /api/analytics/visit - Track Visit", True,
                                    "Visit tracking successful with correct data", data)
                    else:
                        self.log_test("POST /api/analytics/visit - Track Visit", False,
                                    "Response data doesn't match submitted data")
                else:
                    self.log_test("POST /api/analytics/visit - Track Visit", False,
                                f"Missing required fields in response: {data}")
            else:
                self.log_test("POST /api/analytics/visit - Track Visit", False,
                            f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            self.log_test("POST /api/analytics/visit - Track Visit", False, f"Request failed: {str(e)}")
    
    def test_get_analytics(self):
        """Test GET /api/analytics - should return analytics data"""
        try:
            response = requests.get(f"{API_BASE}/analytics", timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                required_fields = ['total_visits', 'recent_visits']
                if all(field in data for field in required_fields):
                    if (isinstance(data['total_visits'], int) and 
                        isinstance(data['recent_visits'], list)):
                        # Validate recent visits structure if any exist
                        if data['recent_visits']:
                            visit = data['recent_visits'][0]
                            visit_fields = ['id', 'page', 'timestamp']
                            if all(field in visit for field in visit_fields):
                                self.log_test("GET /api/analytics - Get Analytics", True,
                                            f"Analytics data retrieved: {data['total_visits']} total visits, {len(data['recent_visits'])} recent visits",
                                            {"total_visits": data['total_visits'], "recent_count": len(data['recent_visits'])})
                            else:
                                self.log_test("GET /api/analytics - Get Analytics", False,
                                            f"Recent visit missing required fields: {visit}")
                        else:
                            self.log_test("GET /api/analytics - Get Analytics", True,
                                        f"Analytics data retrieved: {data['total_visits']} total visits, no recent visits",
                                        {"total_visits": data['total_visits'], "recent_count": 0})
                    else:
                        self.log_test("GET /api/analytics - Get Analytics", False,
                                    f"Invalid data types in response: {data}")
                else:
                    self.log_test("GET /api/analytics - Get Analytics", False,
                                f"Missing required fields in response: {data}")
            else:
                self.log_test("GET /api/analytics - Get Analytics", False,
                            f"HTTP {response.status_code}: {response.text}")
                
        except Exception as e:
            self.log_test("GET /api/analytics - Get Analytics", False, f"Request failed: {str(e)}")
    
    def test_error_handling(self):
        """Test error handling with invalid data"""
        print("=== Testing Error Handling ===")
        
        # Test invalid contact submission (missing required fields)
        try:
            response = requests.post(f"{API_BASE}/contact", 
                                   json={"name": "Test"}, 
                                   timeout=10,
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 422:  # FastAPI validation error
                self.log_test("POST /api/contact - Invalid Data", True,
                            "Correctly rejected invalid contact data with 422 status")
            elif response.status_code >= 400:
                self.log_test("POST /api/contact - Invalid Data", True,
                            f"Correctly rejected invalid data with {response.status_code} status")
            else:
                self.log_test("POST /api/contact - Invalid Data", False,
                            f"Should have rejected invalid data but got {response.status_code}")
        except Exception as e:
            self.log_test("POST /api/contact - Invalid Data", False, f"Request failed: {str(e)}")
        
        # Test invalid analytics submission
        try:
            response = requests.post(f"{API_BASE}/analytics/visit", 
                                   json={}, 
                                   timeout=10,
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 422:  # FastAPI validation error
                self.log_test("POST /api/analytics/visit - Invalid Data", True,
                            "Correctly rejected invalid analytics data with 422 status")
            elif response.status_code >= 400:
                self.log_test("POST /api/analytics/visit - Invalid Data", True,
                            f"Correctly rejected invalid data with {response.status_code} status")
            else:
                self.log_test("POST /api/analytics/visit - Invalid Data", False,
                            f"Should have rejected invalid data but got {response.status_code}")
        except Exception as e:
            self.log_test("POST /api/analytics/visit - Invalid Data", False, f"Request failed: {str(e)}")
    
    def run_all_tests(self):
        """Run all backend API tests"""
        print(f"=== Backend API Testing for JalwaGamesZone Clone ===")
        print(f"Backend URL: {BACKEND_URL}")
        print(f"API Base: {API_BASE}")
        print()
        
        # Test all endpoints
        self.test_hello_world()
        self.test_contact_submission()
        self.test_get_contacts()
        self.test_analytics_visit()
        self.test_get_analytics()
        self.test_error_handling()
        
        # Print summary
        print("=== Test Summary ===")
        print(f"Total Tests: {self.passed_tests + self.failed_tests}")
        print(f"Passed: {self.passed_tests}")
        print(f"Failed: {self.failed_tests}")
        
        if self.failed_tests > 0:
            print("\n=== Failed Tests ===")
            for result in self.test_results:
                if not result['success']:
                    print(f"❌ {result['test']}: {result['message']}")
        
        return self.failed_tests == 0

if __name__ == "__main__":
    tester = BackendTester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)