from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('restaurants', '0009_restaurant_latitude_restaurant_longitude'),
    ]

    operations = [
        migrations.RunSQL(
            sql="DROP TABLE IF EXISTS restaurants_restaurantowner;",
            reverse_sql="" 
        ),
    ]
