import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def final_fix():
    with connection.cursor() as cursor:
        # 1. Drop potential bad FKs
        fks_to_drop = [
            "restaurants_restaurant_owner_id_9dd1f260_fk_restaurant",
            "restaurants_restaurant_owner_id_corrected_fk"
        ]
        
        for fk in fks_to_drop:
            try:
                print(f"Dropping FK: {fk}...")
                cursor.execute(f"ALTER TABLE restaurants_restaurant DROP FOREIGN KEY {fk}")
                print("Dropped.")
            except Exception as e:
                print(f"Msg: {e}")

        # 2. Modify Column to BIGINT
        print("Modifying owner_id to BIGINT...")
        try:
            cursor.execute("ALTER TABLE restaurants_restaurant MODIFY owner_id BIGINT NULL")
            print("Modified owner_id successfully.")
        except Exception as e:
            print(f"Error modifying column: {e}")

        # 3. Add FK
        print("Adding corrected FK...")
        try:
            cursor.execute("""
                ALTER TABLE restaurants_restaurant 
                ADD CONSTRAINT restaurants_restaurant_owner_id_corrected_fk 
                FOREIGN KEY (owner_id) REFERENCES users_userprofile(id)
            """)
            print("Added corrected FK successfully.")
        except Exception as e:
            print(f"Error adding FK: {e}")

if __name__ == "__main__":
    final_fix()
