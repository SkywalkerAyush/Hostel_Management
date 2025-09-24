from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from .models import Parcel
from .forms import ParcelForm 
from django.contrib.auth.decorators import login_required
import os
from twilio.rest import Client

@login_required
def parcel_list(request):
    if request.user.is_staff:
        parcels = Parcel.objects.filter(status='PENDING').order_by('-received_at')
    else:
        parcels = Parcel.objects.filter(student=request.user, status='PENDING').order_by('-received_at')

    context = {
        'parcels': parcels
    }
    return render(request,'parcels/parcel_list.html', context)

@login_required
@require_POST
def collect_parcel(request, pk):
    parcel = get_object_or_404(Parcel, pk=pk)
    parcel.status = 'COLLECTED'
    parcel.save()
    
    response = HttpResponse("")
    response['HX-Trigger'] = 'parcelUpdated'
    return response

@login_required
def add_parcel_form(request):
    form = ParcelForm()
    return render(request, 'parcels/partials/parcel_form.html', {'form': form})

@login_required
@require_POST
def add_parcel(request):
    form = ParcelForm(request.POST)
    if form.is_valid():
        # 1. Save the form and get the new parcel object
        parcel = form.save() 

        # 2. --- NEW: SEND SMS NOTIFICATION ---
        try:
            phone_number = parcel.student.profile.phone_number
            if phone_number:
                client = Client(os.environ.get('TWILIO_ACCOUNT_SID'), os.environ.get('TWILIO_AUTH_TOKEN'))
                
                message_body = (
                    f"Hi {parcel.student.username}, a parcel has arrived for you at the "
                    f"Brahmaputra Hostel front desk. Description: {parcel.description}"
                )
                
                message = client.messages.create(
                    body=message_body,
                    from_=os.environ.get('TWILIO_PHONE_NUMBER'),
                    to=phone_number
                )
                print(f"SMS Sent successfully! SID: {message.sid}")
        except Exception as e:
            # If sending SMS fails, we don't want to crash the app.
            # We just print the error to the Django terminal.
            print(f"Error sending SMS: {e}")
        # --- END OF NEW CODE ---

        # This part is unchanged
        parcels = Parcel.objects.filter(status='PENDING').order_by('-received_at')
        return render(request, 'parcels/partials/parcel_list_content.html', {'parcels': parcels})
    else:
        return render(request, 'parcels/partials/parcel_form.html', {
            'form': form
        })



# from django.shortcuts import render , get_object_or_404
# from django.http import HttpResponse
# from django.views.decorators.http import require_POST
# from .models import Parcel
# from .forms import ParcelForm 
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.models import User
# import os
# from twilio.rest import Client
# from django.conf import settings


# @login_required
# def parcel_list(request):
#     if request.user.is_staff:
#         parcels = Parcel.objects.filter(status='PENDING').order_by('-received_at')
#     else:
#         parcels = Parcel.objects.filter(student=request.user,status='PENDING').order_by('-received_at')

#     context = {
#         'parcels' : parcels
#     }
#     return render(request,'parcels/parcel_list.html',context)

# @login_required
# @require_POST
# def collect_parcel(request,pk):
#     parcel = get_object_or_404(Parcel,pk=pk)
#     parcel.status = 'COLLECTED'
#     parcel.save()
    
#     # Create an empty response to remove the table row
#     response = HttpResponse("")
#     # Add the special header to trigger our custom event
#     response['HX-Trigger'] = 'parcelUpdated'
#     return response

# @login_required   
# def add_parcel_form(request):
#     form = ParcelForm()
#     return render(request, 'parcels/partials/parcel_form.html', {'form': form})

# @login_required
# @require_POST
# def add_parcel(request):
#     form = ParcelForm(request.POST)
#     if form.is_valid():
#         form.save()
#         # On success, re-fetch all parcels and return the updated list partial
#         parcels = Parcel.objects.filter(status='PENDING').order_by('-received_at')
#         return render(request, 'parcels/partials/parcel_list_content.html', {'parcels': parcels})
#     else:
#         # On failure, re-render the form partial with the validation errors
#         # Note: This is now a modal form, so we must wrap it in the modal component
#         return render(request, 'parcels/partials/parcel_form.html', {
#             'form': form
#         })








# # Explanation

# # ​from django.shortcuts import render: Imports Django's render shortcut, which is used to combine a template with a context dictionary and return an HTTP response.
# # ​from .models import Parcel: Imports your Parcel model so you can interact with the parcels_parcel database table.
# # ​def parcel_list(request):: Defines the view function. It always takes a request object as its first argument, which contains information about the current web request.

# # ​Parcel.objects.filter(status='PENDING'): This is the Django ORM in action.

# # ​Parcel.objects: This is the manager that lets you perform database queries on the Parcel model.
# # ​.filter(status='PENDING'): This retrieves all Parcel objects from the database where the status field is exactly 'PENDING'. This is equivalent to the SQL WHERE status = 'PENDING'.
# # ​.order_by('-received_at'): This sorts the results. The - sign indicates descending order, so the newest parcels will appear first.


# # ​context = {'parcels': pending_parcels}: A "context" is a dictionary where the keys are the names you'll use in the template, and the values are the data. Here, we're making our list of parcel objects available in the template under the name parcels.
# # ​return render(...): This function takes the request object, the path to the template file ('parcels/parcel_list.html'), and the context dictionary, and it generates the final HTML page to send to the user's browser.


