from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True)
    is_owner = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

class OTP(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.otp_code}"

class CustomerManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_owner=False, user__is_staff=False)

class Customer(UserProfile):
    objects = CustomerManager()
    class Meta:
        proxy = True
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'

class RestaurantOwnerManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_owner=True, user__is_staff=False)

class RestaurantOwner(UserProfile):
    objects = RestaurantOwnerManager()
    class Meta:
        proxy = True
        verbose_name = 'Restaurant Owner'
        verbose_name_plural = 'Restaurant Owners'
