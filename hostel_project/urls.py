
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import HttpResponse

def home_view(request):
    return HttpResponse("This is the Homepage")

urlpatterns = [
    path('', include('dashboard.urls')), 
    # path("", home_view),
    path('admin/', admin.site.urls),
    path('parcels/',include('parcels.urls')),
    path('facilities/',include('facilities.urls')),
    path('accounts/',include('accounts.urls')),
    path('services/', include('services.urls')),
]



