import os
import django
import sys
import re

# Setup Django environment
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from restaurants.models import Restaurant

def verify():
    # Ensure admin user exists
    if not User.objects.filter(username='admin').exists():
        print("Admin user not found, creating...")
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    else:
        u = User.objects.get(username='admin')
        if not u.check_password('admin'):
             u.set_password('admin')
             u.save()

    # Create a restaurant if none exists
    if not Restaurant.objects.exists():
        Restaurant.objects.create(name="Test Rest", location="Loc", slug="test-rest")

    c = Client()
    if not c.login(username='admin', password='admin'):
        print("Login failed")
        return

    print("Logged in successfully.")

    # Get Restaurant Change List
    response = c.get('/admin/restaurants/restaurant/')
    if response.status_code != 200:
        print(f"Error fetching page: {response.status_code}")
        return

    content = response.content.decode('utf-8')
    
    # Check for the link
    if "View Menu (" in content:
        print("Found 'View Menu' link text.")
        
        # Regex to find the link
        # href="/admin/menu/menuitem/?restaurant__id__exact=1"
        search_pattern = r'href="([^"]+/admin/menu/menuitem/\?restaurant__id__exact=\d+)"'
        match = re.search(search_pattern, content)
        if match:
            print(f"SUCCESS: Found link verification URL: {match.group(1)}")
        else:
            print("WARNING: 'View Menu' text found but URL pattern did not match.")
            print("Creating debug file...")
            with open("debug_admin_response.html", "w", encoding="utf-8") as f:
                f.write(content)
    else:
        print("FAILED: 'View Menu' text NOT found in response.")
        with open("debug_admin_response.html", "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == "__main__":
    verify()
