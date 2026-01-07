from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/', blank=True)

    def __str__(self):
        return self.name

class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='restaurants/', blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    delivery_time = models.CharField(max_length=50, blank=True)
    cuisines = models.CharField(max_length=255, blank=True)
    offer = models.CharField(max_length=100, blank=True)  # For offer text like "50% OFF"
    owner = models.ForeignKey('users.UserProfile', on_delete=models.CASCADE, related_name='restaurants', blank=True, null=True)
    capacity = models.IntegerField(blank=True, null=True)
    opening_time = models.TimeField(blank=True, null=True)
    closing_time = models.TimeField(blank=True, null=True)
    home_delivery = models.BooleanField(default=True)
    veg_non_veg = models.CharField(max_length=20, choices=[('veg', 'Veg'), ('non-veg', 'Non-Veg'), ('both', 'Both')], default='both', db_column='veg_nonveg')
    cost_for_two = models.IntegerField(default=300)
    is_approved = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    latitude = models.FloatField(default=1.3521) # Default to Singapore
    longitude = models.FloatField(default=103.8198)

    def __str__(self):
        return self.name
