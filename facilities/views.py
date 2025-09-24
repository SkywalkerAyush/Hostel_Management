from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST 
from django.db.models import Count, Q
from .models import WashingRoom, WashingMachine, EquipmentType

@login_required
def washing_machine_list(request):
    # Fetch all washing rooms. We use prefetch_related for efficiency.
    washing_rooms = WashingRoom.objects.prefetch_related('machines').all()
    
    context = {
        'washing_rooms': washing_rooms,
    }
    return render(request, 'facilities/washing_machine_list.html', context)

# ... (washing_machine_list view is unchanged) ...

# Add this new view
@require_POST
@login_required
def update_machine_status(request, pk):
    machine = get_object_or_404(WashingMachine, pk=pk)
    
    # New logic: toggle the status
    if machine.status == 'AVAILABLE':
        machine.status = 'IN_USE'
    elif machine.status == 'IN_USE':
        machine.status = 'AVAILABLE'
    
    machine.save()
        
    # After updating, return the updated card partial
    return render(request, 'facilities/partials/machine_card.html', {'machine': machine})

@login_required
def equipment_list(request):
    equipment_types = EquipmentType.objects.annotate(
        borrowed_count = Count('items',filter=Q(items__status='BORROWED'))
    )
    context = {
        'equipment_types' : equipment_types,
    }

    return render(request,'facilities/equipment_list.html',context)

@login_required
def equipment_detail(request, type_pk):
    equipment_type = get_object_or_404(EquipmentType, pk=type_pk)
    # Fetch items and their active loans
    items = equipment_type.items.all()
    for item in items:
        item.loan = EquipmentLoan.objects.filter(equipment_item=item, returned_at__isnull=True).first()

    context = {
        'equipment_type': equipment_type,
        'items': items,
    }
    return render(request, 'facilities/equipment_detail.html', context)


from django.utils import timezone
from datetime import timedelta
from .models import EquipmentLoan, EquipmentItem # Add EquipmentItem

# ... (other views) ...

@require_POST
@login_required
def toggle_equipment_loan(request, item_pk):
    item = get_object_or_404(EquipmentItem, pk=item_pk)

    if item.status == 'AVAILABLE':
        # Logic to BORROW the item
        loan = EquipmentLoan.objects.create(
            student=request.user,
            equipment_item=item,
            due_back_at=timezone.now() + timedelta(days=1) # Item is due in 7 days
        )
        item.status = 'BORROWED'
        item.save()
    elif item.status == 'BORROWED':
        # Logic to RETURN the item
        try:
            loan = EquipmentLoan.objects.get(equipment_item=item, returned_at__isnull=True)
            #security check
            if request.user == loan.student or request.user.is_staff:
                loan.returned_at = timezone.now()
                loan.save()
                item.status = 'AVAILABLE'
                item.save()
        except EquipmentLoan.DoesNotExist:
            # Handle cases where a loan record might be missing, though unlikely
            pass

    # For the template, find the current loan (if any) to display details
    current_loan = EquipmentLoan.objects.filter(equipment_item=item, returned_at__isnull=True).first()

    return render(request, 'facilities/partials/equipment_item_row.html', {
        'item': item, 
        'loan': current_loan
    })




