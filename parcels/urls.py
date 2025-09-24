#parcels / urls.py

from django.urls import path
from parcels import views # . means curr directory

urlpatterns = [
    path('', views.parcel_list, name='parcel-list'),
    path('collect/<int:pk>/', views.collect_parcel, name='collect-parcel'),

    # Add this new URL for getting the form
    path('add-form/', views.add_parcel_form, name='add-parcel-form'),
    path('add/', views.add_parcel, name='add-parcel'),
]



# Explanation

# ​from django.urls import path: Imports Django's function for defining URL patterns.
# ​from . import views: Imports the views.py file from the current app directory (.). We will create the function parcel_list in that file next.
# ​urlpatterns = [...]: A standard Python list that Django looks for to find the app's URLs.

# ​path('', views.parcel_list, name='parcel-list'): This is the actual URL pattern.

# ​'': An empty string means this pattern matches the root URL of the app (e.g., /parcels/).
# ​views.parcel_list: This tells Django to run the parcel_list function from our views.py file when the URL matches.
# ​name='parcel-list': This gives a unique name to our URL pattern. Naming URLs is a best practice that makes them easy to reference later in your code.

# Explanation #2

# ​path('collect/<int:pk>/', ...): This defines the new URL pattern.
# ​<int:pk>: This is a path converter. It tells Django to match a segment of the URL that is an integer and to capture its value into a keyword argument named pk (primary key). For example, a request to /collect/5/ will match this pattern, and the view will receive pk=5.






