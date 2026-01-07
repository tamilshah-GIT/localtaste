
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from rest_framework.test import APIClient
from django.contrib.auth.models import User
from users.models import OTP

def verify_otp_flow():
    # 1. Setup User
    email = "otp_test_user@example.com"
    user, created = User.objects.get_or_create(username="otp_user", email=email)
    user.set_password('password123')
    user.save()
    
    client = APIClient()

    # 2. Request OTP
    print(f"Requesting OTP for {email}...")
    response = client.post('/api/generate-otp/', {'email': email}, format='json')
    if response.status_code == 200:
        print("SUCCESS: OTP Generation API returned 200.")
    else:
        print(f"FAIL: OTP Generation failed: {response.data}")
        return

    # 3. Retrieve OTP from DB (Simulation of checking email)
    try:
        otp_record = OTP.objects.get(user=user)
        otp_code = otp_record.otp_code
        print(f"DEBUG: Retrieved OTP from DB: {otp_code}")
    except OTP.DoesNotExist:
        print("FAIL: OTP not found in DB.")
        return

    # 4. Verify OTP
    print(f"Verifying OTP {otp_code}...")
    response = client.post('/api/verify-otp/', {'email': email, 'otp': otp_code}, format='json')
    
    if response.status_code == 200:
        print("SUCCESS: OTP Verification API returned 200.")
        if response.data.get('email') == email:
            print("VERIFIED: Login successful, user authenticated.")
        else:
            print("FAIL: Response data mismatch.")
    else:
        print(f"FAIL: OTP Verification failed: {response.data}")

    # 5. Cleanup
    otp_record.delete()
    print("Cleanup complete.")

if __name__ == '__main__':
    verify_otp_flow()
