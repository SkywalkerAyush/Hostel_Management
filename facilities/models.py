from django.db import models
from django.contrib.auth.models import User # We'll need the User model

class WashingRoom(models.Model):
    room_code = models.CharField(max_length=20, unique=True, help_text="e.g., A-101, B-WING-GF")
    description = models.CharField(max_length=100, blank=True, help_text="e.g., First Floor, North Wing")

    def __str__(self):
        return self.room_code

class WashingMachine(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('IN_USE', 'In Use'),
        ('MAINTENANCE', 'Maintenance'),
    ]

    room = models.ForeignKey(WashingRoom, on_delete=models.CASCADE, related_name='machines')
    machine_number = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')

    def __str__(self):
        return f"{self.room.room_code} - Machine {self.machine_number}"
    

    # facilities/models.py

# ... (WashingRoom and WashingMachine models are unchanged) ...

class EquipmentType(models.Model):
    name = models.CharField(max_length=100, unique=True) # e.g., Basketball, Cricket Bat
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.name

class EquipmentItem(models.Model):
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('BORROWED', 'Borrowed'),
        ('MAINTENANCE', 'Maintenance'),
    ]
    equipment_type = models.ForeignKey(EquipmentType, on_delete=models.CASCADE, related_name='items')
    item_id = models.CharField(max_length=50, unique=True) # e.g., BB-01 for Basketball 1
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')

    def __str__(self):
        return self.item_id

class EquipmentLoan(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    equipment_item = models.ForeignKey(EquipmentItem, on_delete=models.CASCADE)
    borrowed_at = models.DateTimeField(auto_now_add=True)
    due_back_at = models.DateTimeField()
    returned_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.equipment_item.item_id} loaned to {self.student.username}"

