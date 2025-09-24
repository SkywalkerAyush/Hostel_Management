from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .forms import RoomCleaningForm, OtherRequestForm
from .models import ServiceRequest
from django.utils import timezone


# Add this new view. It should be the first view in the file.
@login_required
def service_dispatch_view(request):
    if request.user.is_staff:
        # If user is staff, send them to the list of all requests
        return redirect('service-request-list')
    else:
        # If user is a student, send them to the form to create a request
        return redirect('service-request-create')


@login_required
def service_request_create(request):
    # Handle form submission
    if request.method == 'POST':
        request_type = request.POST.get('request_type')
        if request_type == 'cleaning':
            form = RoomCleaningForm(request.POST)
            if form.is_valid():
                service_request = form.save(commit=False)
                service_request.student = request.user
                service_request.category = 'CLEANING'
                service_request.save()
                return redirect('dashboard_dispatch') # Redirect to dashboard on success
        elif request_type == 'other':
            form = OtherRequestForm(request.POST)
            if form.is_valid():
                service_request = form.save(commit=False)
                service_request.student = request.user
                service_request.category = 'OTHER'
                service_request.save()
                return redirect('dashboard_dispatch') # Redirect to dashboard on success

    # Display blank forms for a GET request
    cleaning_form = RoomCleaningForm()
    other_form = OtherRequestForm()

    context = {
        'cleaning_form': cleaning_form,
        'other_form': other_form
    }
    return render(request, 'services/service_request_form.html', context)


@login_required
def service_request_list(request):
    # Ensure only staff can access this page
    if not request.user.is_staff:
        return redirect('dashboard_dispatch') # Or some other appropriate page

    # Get all requests, newest first
    all_requests = ServiceRequest.objects.all().order_by('-created_at')
    
    context = {
        'requests': all_requests
    }
    return render(request, 'services/service_request_list.html', context)

@require_POST
@login_required
def resolve_service_request(request, pk):
    service_request = get_object_or_404(ServiceRequest, pk=pk)
    
    if service_request.status != 'RESOLVED':
        service_request.status = 'RESOLVED'
        service_request.resolved_at = timezone.now()
        service_request.save()

    # Create a response that will trigger the dashboard card to update
    response = render(request, 'services/partials/service_request_card.html', {'req': service_request})
    response['HX-Trigger'] = 'requestUpdated'
    return response
