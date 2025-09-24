from django.db import models
from django.contrib.auth.models import User

class ServiceRequest(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
    ]
    
    # UPDATED: We've removed Plumbing and Electrical
    # ... (STATUS_CHOICES and CATEGORY_CHOICES are unchanged) ...

    CATEGORY_CHOICES = [
        ('CLEANING', 'Room Cleaning'),
        ('OTHER', 'Other'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField(blank=True) # Now optional
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    # Add these new optional fields
    room_number = models.CharField(max_length=10, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    preferred_timing = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.get_category_display()} request from {self.student.username}"

