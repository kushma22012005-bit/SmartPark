from django.contrib import admin
from .models import ParkingSlot, ParkingRecord


@admin.register(ParkingSlot)
class ParkingSlotAdmin(admin.ModelAdmin):
    list_display = (
        'slot_number',
        'slot_type',
        'status',
    )

    list_filter = (
        'slot_type',
        'status',
    )

    search_fields = (
        'slot_number',
    )


@admin.register(ParkingRecord)
class ParkingRecordAdmin(admin.ModelAdmin):
    list_display = (
        'vehicle_number',
        'vehicle_type',
        'slot',
        'entry_time',
        'exit_time',
        'amount',
        'is_active',
    )

    list_filter = (
        'vehicle_type',
        'is_active',
    )

    search_fields = (
        'vehicle_number',
        'slot__slot_number',
    )

    readonly_fields = (
        'entry_time',
        'exit_time',
        'duration_hours',
        'amount',
    )