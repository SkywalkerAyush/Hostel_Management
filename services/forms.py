# services/forms.py
from django import forms
from .models import ServiceRequest

class RoomCleaningForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['room_number', 'phone_number', 'preferred_timing']

class OtherRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['description']
