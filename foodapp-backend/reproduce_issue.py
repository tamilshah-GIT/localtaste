
import requests
import json

url = "http://127.0.0.1:8000/api/owner-register/"

payload = {
    "restaurant_name": "Test Restaurant",
    "email": "owner@test.com",
    "password1": "password123",
    "password2": "password123",
    "address": "123 Test St",
    # "cuisines": "Indian",  # Intentionally removed to test validaton
    "veg_non_veg": "both",
    "capacity": 50,
    "opening_time": "10:00",
    "closing_time": "22:00",
    "home_delivery": "true"
}

try:
    response = requests.post(url, json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.text}")
except Exception as e:
    print(f"Error: {e}")
