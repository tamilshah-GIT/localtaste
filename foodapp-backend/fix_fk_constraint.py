import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def fix_fk_incompatibility():
    with connection.cursor() as cursor:
        print("1. Determining target column type...")
        cursor.execute("DESCRIBE users_userprofile")
        rows = cursor.fetchall()
        target_type = None
        for row in rows:
            if row[0] == 'id':
                target_type = row[1] # e.g., 'bigint(20)'
                print(f"Target users_userprofile.id type: {target_type}")
                break
        
        if not target_type:
            print("Could not find id column in users_userprofile")
            return

        print(f"2. modifying restaurants_restaurant.owner_id to {target_type}...")
        try:
            # Modify column to match target type. Assuming it is nullable (null=True in model)
            cursor.execute(f"ALTER TABLE restaurants_restaurant MODIFY owner_id {target_type} NULL")
            print("Modified owner_id column successfully.")
        except Exception as e:
            print(f"Error modifying column: {e}")

        print("3. Attempting to add correct Foreign Key...")
        try:
            cursor.execute("""
                ALTER TABLE restaurants_restaurant 
                ADD CONSTRAINT restaurants_restaurant_owner_id_corrected_fk 
                FOREIGN KEY (owner_id) REFERENCES users_userprofile(id)
            """)
            print("Added new constraint successfully.")
        except Exception as e:
            print(f"Error adding constraint: {e}")

if __name__ == "__main__":
    fix_fk_incompatibility()
