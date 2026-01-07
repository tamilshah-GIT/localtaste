import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def smart_fix():
    with connection.cursor() as cursor:
        # 1. Find existing FKs on owner_id
        cursor.execute("""
            SELECT CONSTRAINT_NAME 
            FROM information_schema.KEY_COLUMN_USAGE 
            WHERE TABLE_SCHEMA = DATABASE() 
            AND TABLE_NAME = 'restaurants_restaurant' 
            AND COLUMN_NAME = 'owner_id' 
            AND REFERENCED_TABLE_NAME IS NOT NULL
        """)
        fks = cursor.fetchall()
        
        print(f"Found existing FKs: {fks}")
        
        for fk in fks:
            constraint_name = fk[0]
            print(f"Dropping FK: {constraint_name}...")
            try:
                cursor.execute(f"ALTER TABLE restaurants_restaurant DROP FOREIGN KEY {constraint_name}")
                print("Dropped.")
            except Exception as e:
                print(f"Error dropping {constraint_name}: {e}")

        # 2. Modify Column
        print("Modifying owner_id to BIGINT...")
        try:
            cursor.execute("ALTER TABLE restaurants_restaurant MODIFY owner_id BIGINT NULL")
            print("Modified successfully.")
        except Exception as e:
            print(f"Error modifying: {e}")

        # 3. Add FK
        print("Adding corrected FK...")
        try:
            cursor.execute("""
                ALTER TABLE restaurants_restaurant 
                ADD CONSTRAINT restaurants_restaurant_owner_id_corrected_fk 
                FOREIGN KEY (owner_id) REFERENCES users_userprofile(id)
            """)
            print("FK Added successfully.")
        except Exception as e:
            print(f"Error adding FK: {e}")

if __name__ == "__main__":
    smart_fix()
