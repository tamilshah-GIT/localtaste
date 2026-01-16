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
    slug = models.SlugField(max_length=255, unique=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Review(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey('users.UserProfile', on_delete=models.CASCADE, null=True, blank=True)
    reviewer_name = models.CharField(max_length=100, blank=True) 
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.restaurant.name} - {self.rating} stars"

class Booking(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='bookings')
    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    date = models.DateField()
    time = models.TimeField()
    guests = models.IntegerField()
    status = models.CharField(max_length=20, default='Pending', choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Rejected', 'Rejected'), ('Cancelled', 'Cancelled')])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking for {self.customer_name} at {self.restaurant.name}"
