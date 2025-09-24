# dashboard/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from parcels.models import Parcel
from facilities.models import  WashingMachine, EquipmentLoan
from services.models import ServiceRequest
# This is our new "gatekeeper" view
@login_required
def dashboard_dispatch_view(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    else:
        return redirect('student_dashboard')

@login_required
def admin_dashboard_view(request):
    # Parcel queries
    pending_parcels_count = Parcel.objects.filter(status='PENDING').count()
    recent_parcels = Parcel.objects.filter(status='PENDING').order_by('-received_at')[:5]

    # Washing machine queries
    available_machines_count = WashingMachine.objects.filter(status='AVAILABLE').count()
    total_machines_count = WashingMachine.objects.count()

    # 3. Add query for overdue equipment
    overdue_equipment_count = EquipmentLoan.objects.filter(
        returned_at__isnull=True, 
        due_back_at__lt=timezone.now()
    ).count()

    #4 services
    pending_requests_count = ServiceRequest.objects.filter(status='PENDING').count()

    context = {
        'pending_parcels_count': pending_parcels_count,
        'recent_parcels': recent_parcels,
        'available_machines_count': available_machines_count,
        'total_machines_count': total_machines_count,
        # 4. Add the new count to the context
        'overdue_equipment_count': overdue_equipment_count,
        'pending_requests_count': pending_requests_count,
    } 
    return render(request, 'dashboard/admin_dashboard.html', context)


def get_parcel_stats_card(request):
    pending_parcels_count = Parcel.objects.filter(status='PENDING').count()
    context = {'pending_parcels_count': pending_parcels_count}
    return render(request, 'dashboard/partials/parcel_stats_card.html', context)

# Add this new view for the student dashboard
@login_required
def student_dashboard_view(request):
    # We'll add student-specific data here later
    return render(request, 'dashboard/student_dashboard.html')

def get_room_service_stats_card(request):
    pending_requests_count = ServiceRequest.objects.filter(status='PENDING').count()
    context = {'pending_requests_count': pending_requests_count}
    return render(request, 'dashboard/partials/room_service_stats_card.html', context)

@login_required
def student_dashboard_view(request):
    # Query for data related ONLY to the logged-in student
    my_parcels_count = Parcel.objects.filter(student=request.user, status='PENDING').count()
    
    my_loans_count = EquipmentLoan.objects.filter(student=request.user, returned_at__isnull=True).count()
    
    my_requests_count = ServiceRequest.objects.filter(
        student=request.user, 
        status__in=['PENDING', 'IN_PROGRESS']
    ).count()

    context = {
        'my_parcels_count': my_parcels_count,
        'my_loans_count': my_loans_count,
        'my_requests_count': my_requests_count,
    }
    return render(request, 'dashboard/student_dashboard.html', context)






