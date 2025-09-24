# services/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # This is now the main entry point for the "Room Service" link
    path('', views.service_dispatch_view, name='service-dispatch'),
    
    # This is the page for students to create a request
    path('new/', views.service_request_create, name='service-request-create'),
    
    # This is the new page for admins to see all requests
    path('all/', views.service_request_list, name='service-request-list'),

    path('request/<int:pk>/resolve/', views.resolve_service_request, name='resolve-service-request'),
]
