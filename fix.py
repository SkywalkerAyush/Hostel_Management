# fix_profiles.py
import os
import django

# Set up the Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hostel_project.settings')
django.setup()

# Import the models
from django.contrib.auth.models import User
from accounts.models import UserProfile

print("Searching for users without profiles...")

# Find all users who do not have a related UserProfile
users_without_profiles = User.objects.filter(profile__isnull=True)

if not users_without_profiles.exists():
    print("All users already have profiles. No action needed.")
else:
    # Loop through them and create a profile for each one
    for user in users_without_profiles:
        UserProfile.objects.create(user=user)
        print(f"Created profile for {user.username}")

print("Done.")