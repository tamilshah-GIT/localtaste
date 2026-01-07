import os
import django
import sys

# Setup Django environment
sys.path.append('d:/uncle assignment/Food app/03.01.2026/newtesting/testing/foodapp-backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from menu.models import MenuItem

def approve_all_menu_items():
    print("Approving all existing menu items...")
    count = MenuItem.objects.all().update(is_approved=True)
    print(f"Updated {count} menu items to be Approved.")

if __name__ == '__main__':
    approve_all_menu_items()
