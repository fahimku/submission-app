"""
Simple test script to verify API functionality
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_health_check():
    """Test health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/api/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_submit_data():
    """Test data submission"""
    print("Testing data submission...")
    data = {
        "name": "John Doe",
        "age": 25
    }
    response = requests.post(
        f"{BASE_URL}/api/submit",
        headers={"Content-Type": "application/json"},
        data=json.dumps(data)
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_get_submissions():
    """Test getting all submissions"""
    print("Testing get submissions...")
    response = requests.get(f"{BASE_URL}/api/submissions")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}\n")

if __name__ == "__main__":
    print("=" * 50)
    print("API Test Suite")
    print("=" * 50 + "\n")
    
    try:
        test_health_check()
        test_submit_data()
        test_get_submissions()
        
        print("=" * 50)
        print("All tests completed!")
        print("=" * 50)
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API.")
        print("Make sure the Flask server is running on http://localhost:5000")
    except Exception as e:
        print(f"Error: {str(e)}")

