# facilities/urls.py
from django.urls import path
from . import views

# facilities/urls.py
urlpatterns = [
    path('washing-machines/', views.washing_machine_list, name='washing-machine-list'),
    # Add this new URL
    path('machines/<int:pk>/update-status/', views.update_machine_status, name='update-machine-status'),

    #sports 
    path('equipment/',views.equipment_list,name='equipment-list'),

    path('equipment/<int:type_pk>/', views.equipment_detail, name='equipment-detail'),

    path('equipment/item/<int:item_pk>/toggle-loan/', views.toggle_equipment_loan, name='toggle-equipment-loan'),
]

