from django.contrib import admin
from .models import WashingRoom, WashingMachine, EquipmentItem, EquipmentLoan,EquipmentType

admin.site.register(WashingRoom)
admin.site.register(WashingMachine)


admin.site.register(EquipmentType)
admin.site.register(EquipmentItem)
admin.site.register(EquipmentLoan)