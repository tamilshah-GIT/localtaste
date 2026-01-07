import os
import django
from django.db import connection

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'foodapp_backend.settings')
django.setup()

def fix_schema():
    with connection.cursor() as cursor:
        cursor.execute('SHOW CREATE TABLE restaurants_restaurant')
        schema = cursor.fetchone()[1]
        print("CURRENT SCHEMA:")
        print(schema)
        
        # 1. Drop veg_non_veg if exists to reset
        try:
           cursor.execute("ALTER TABLE restaurants_restaurant DROP COLUMN veg_non_veg")
           print("Dropped veg_non_veg")
        except:
           pass

        # 2. Add veg_non_veg correctly
        print("Adding veg_non_veg...")
        cursor.execute("ALTER TABLE restaurants_restaurant ADD COLUMN veg_non_veg VARCHAR(20) NOT NULL DEFAULT 'both'")
        
        # 3. Fix others
        print("Fixing optional fields...")
        cursor.execute("ALTER TABLE restaurants_restaurant MODIFY opening_time TIME NULL")
        cursor.execute("ALTER TABLE restaurants_restaurant MODIFY closing_time TIME NULL")
        cursor.execute("ALTER TABLE restaurants_restaurant MODIFY capacity INT NULL")
        
        # 4. Fix home_delivery default
        print("Fixing home_delivery...")
        cursor.execute("ALTER TABLE restaurants_restaurant MODIFY home_delivery TINYINT(1) NOT NULL DEFAULT 1")
        
        print("Schema fix done.")

if __name__ == '__main__':
    fix_schema()
