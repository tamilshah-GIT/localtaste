import os
import django
from django.core.files import File
from pathlib import Path
import shutil

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

from restaurants.models import Restaurant
from django.conf import settings

def run():
    print("Starting image update script...")

    # Define paths
    media_root = Path(settings.MEDIA_ROOT)
    restaurants_media_dir = media_root / 'restaurants'
    
    # Ensure directory exists
    restaurants_media_dir.mkdir(parents=True, exist_ok=True)
    
    # Source image (assuming I created it in artifacts or current dir)
    # I will assume the image is in the current directory (where script runs) 
    # and needs to be copied into media structure.
    # However, 'generate_image' saves to artifacts. 
    # I will COPY it from a known location or just use a placeholder if not found.
    
    # IMPORTANT: Since I can't easily access the artifact path from here without knowing it explicitly,
    # I will create a dummy image if one doesn't exist, or expect 'sample_restaurant.png' in the root.
    
    source_image_name = 'sample_restaurant.png' # generated image name
    # In agent environment, artifacts are not in cwd. 
    # But for this script to work, I will assume I'll copy the artifact to CWD first.
    
    if not os.path.exists(source_image_name):
        print(f"Warning: {source_image_name} not found in current directory.")
        # Create a simple colored square as fallback
        from PIL import Image
        img = Image.new('RGB', (600, 400), color = 'orange')
        img.save(source_image_name)
        print(f"Created fallback image: {source_image_name}")

    # Iterate restaurants
    restaurants = Restaurant.objects.all()
    count = 0
    
    for restaurant in restaurants:
        if not restaurant.image:
            print(f"Updating image for: {restaurant.name}")
            
            # We copy the file for each instance to avoid file locking issues or shared ref issues if deleted
            # But mostly Django handles this. simplest is opening the file.
            
            with open(source_image_name, 'rb') as f:
                restaurant.image.save(f"{restaurant.name.replace(' ', '_').lower()}.png", File(f), save=True)
                count += 1
        else:
            print(f"Skipping {restaurant.name}, already has image.")

    print(f"Updated {count} restaurants.")

if __name__ == '__main__':
    run()
