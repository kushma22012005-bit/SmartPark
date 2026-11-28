from django.db import models


# =========================
# PARKING SLOT MODEL
# =========================

class ParkingSlot(models.Model):

    SLOT_TYPES = [
        ("Bike", "Bike"),
        ("Car", "Car"),
    ]

    SLOT_STATUS = [
        ("Free", "Free"),
        ("Occupied", "Occupied"),
        ("Unavailable", "Unavailable"),
    ]

    slot_number = models.CharField(max_length=20, unique=True)
    slot_type = models.CharField(max_length=10, choices=SLOT_TYPES)
    status = models.CharField(
        max_length=20,
        choices=SLOT_STATUS,
        default="Free"
    )

    def __str__(self):
        return f"{self.slot_number} - {self.slot_type} - {self.status}"


# =========================
# PARKING RECORD MODEL
# =========================

class ParkingRecord(models.Model):

    VEHICLE_TYPES = [
        ("Bike", "Bike"),
        ("Car", "Car"),
    ]

    vehicle_number = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=10, choices=VEHICLE_TYPES)

    slot = models.ForeignKey(
        ParkingSlot,
        on_delete=models.PROTECT,
        related_name="parking_records"
    )

    entry_time = models.DateTimeField(auto_now_add=True)
    exit_time = models.DateTimeField(null=True, blank=True)

    duration_hours = models.FloatField(default=0)
    amount = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        default=0
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.slot.slot_number}"