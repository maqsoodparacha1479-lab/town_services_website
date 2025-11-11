from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    PROFESSION_CHOICES = [
        ('electrician', 'Electrician'),
        ('plumber', 'Plumber'),
        ('car_washer', 'Car Washer'),
        ('owner', 'Property Owner'),
        ('security', 'Security Guard'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, blank=True, null=True)
    profession = models.CharField(max_length=50, choices=PROFESSION_CHOICES, blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.profession or 'No profession'}"


class ServiceProvider(models.Model):
    SERVICE_TYPES = [
        ('Plumber', 'Plumber'),
        ('Electrician', 'Electrician'),
        ('Carpenter', 'Carpenter'),
        ('Car washer','Car washer')
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPES)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return f"{self.name} - {self.service_type}"


class ServiceRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='service_requests')
    provider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_requests')
    service_type = models.CharField(max_length=50)  # e.g., Plumber
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    distance_km = models.FloatField(blank=True, null=True)

    def __str__(self):
        return f"{self.service_type} request from {self.owner.username} to {self.provider.username}"


class Feedback(models.Model):
    SERVICE_CHOICES = [
        ('Plumber', 'Plumber'),
        ('Electrician', 'Electrician'),
        ('Carpenter', 'Carpenter'),
        ('Security Guard', 'Security Guard'),
        ('Car Washer', 'Car Washer'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    rating = models.IntegerField()  # 1 to 5
    comments = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service} ({self.rating} stars)"



from django.db import models

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    service = models.CharField(max_length=50)
    rating = models.IntegerField()
    comments = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service} - {self.rating} stars"
