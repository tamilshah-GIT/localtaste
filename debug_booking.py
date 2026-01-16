import requests
import json

url = "http://localhost:8000/api/bookings/"
data = {
    "restaurant": 1,
    "customer_name": "shah",
    "email": "shah@pbm.sg",
    "phone": "9916397739",
    "date": "2026-01-17",
    "time": "11:00",
    "guests": 5
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    with open("debug_response.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    print("Response saved to debug_response.html")
except Exception as e:
    print(f"Error: {e}")

