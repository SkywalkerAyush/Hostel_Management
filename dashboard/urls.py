# dashboard/urls.py
from django.urls import path
from . import views


urlpatterns = [
    # The gatekeeper is now the root URL for the app
    path('', views.dashboard_dispatch_view, name='dashboard_dispatch'),
    # Specific URL for the admin dashboard
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    # Specific URL for the student dashboard
    path('student-dashboard/', views.student_dashboard_view, name='student_dashboard'),

    path('parcel-stats-card/', views.get_parcel_stats_card, name='get-parcel-stats-card'),

    path('room-service-stats-card/', views.get_room_service_stats_card, name='get-room-service-stats-card'),
]
