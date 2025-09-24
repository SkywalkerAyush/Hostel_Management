# from django.db import models

# class Parcel(models.Model):
#     STATUS_CHOICES = [
#         ('PENDING', 'Pending COllection'),
#         ('COLLECTED', 'Collected')
#     ]
#     student_name = models.CharField(max_length=100)
#     description = models.TextField(blank=True)
#     received_at = models.DateTimeField(auto_now_add=True)
#     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')

#     def __str__(self):
#         return f"Parcel for {self.student_name} ({self.status})"
from django.db import models
from django.contrib.auth.models import User # Make sure User is imported

class Parcel(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending Collection'),
        ('COLLECTED', 'Collected'),
    ]
    # CHANGE THIS:
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='parcels')
    
    # WE ARE REPLACING THIS:
    # student_name = models.CharField(max_length=100)
    
    description = models.TextField(blank=True)
    received_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    collected_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Parcel for {self.student.username}"

