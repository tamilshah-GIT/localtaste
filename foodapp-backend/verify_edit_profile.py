import os
import django
from django.conf import settings

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import UserProfile
from rest_framework.test import APIRequestFactory, force_authenticate
from api.views import CurrentUserView

def verify_edit_profile():
    # Setup
    factory = APIRequestFactory()
    view = CurrentUserView.as_view()
    
    # Create or get test user
    email = "test_profile_update@example.com"
    password = "testpassword123"
    username = "test_profile_user"
    
    try:
        user = User.objects.get(username=username)
        print(f"Using existing user: {user.username}")
    except User.DoesNotExist:
        user = User.objects.create_user(username=username, email=email, password=password)
        print(f"Created new user: {user.username}")
        
    if not hasattr(user, 'userprofile'):
        UserProfile.objects.create(user=user)
        
    # Test GET before update
    request = factory.get('/api/current-user/')
    force_authenticate(request, user=user)
    response = view(request)
    print(f"GET Response status: {response.status_code}")
    print(f"Current Profile: {response.data}")
    
    # Test PUT update
    update_data = {
        'first_name': 'UpdatedFirst',
        'last_name': 'UpdatedLast',
        'phone': '1234567890',
        'address': '123 Update St'
    }
    
    print("\nAttempting to update profile...")
    request = factory.put('/api/current-user/', update_data, format='multipart')
    force_authenticate(request, user=user)
    response = view(request)
    print(f"PUT Response status: {response.status_code}")
    print(f"PUT Response data: {response.data}")
    
    if response.status_code == 200:
        print("Profile update successful!")
        
        # Verify persistence
        user.refresh_from_db()
        print(f"\nVerifying persistence:")
        print(f"First Name: {user.first_name} (Expected: UpdatedFirst)")
        print(f"Last Name: {user.last_name} (Expected: UpdatedLast)")
        print(f"Phone: {user.userprofile.phone} (Expected: 1234567890)")
        print(f"Address: {user.userprofile.address} (Expected: 123 Update St)")
        
        if user.first_name == 'UpdatedFirst' and user.userprofile.phone == '1234567890':
            print("\nVERIFICATION PASSED: Profile updated correctly.")
        else:
            print("\nVERIFICATION FAILED: Data mismatch.")
            
    else:
        print("\nVERIFICATION FAILED: Update request failed.")

if __name__ == "__main__":
    verify_edit_profile()
