
from django.core.management.base import BaseCommand
from myapp.models import ParkingSlot


class Command(BaseCommand):
    help = "Create parking slots for SmartPark"

    def handle(self, *args, **kwargs):

        # Create 20 Bike slots
        for i in range(1, 21):
            ParkingSlot.objects.get_or_create(
                slot_number=f"B{i:02d}",
                defaults={
                    "slot_type": "Bike",
                    "is_occupied": False
                }
            )

        # Create 20 Car slots
        for i in range(1, 21):
            ParkingSlot.objects.get_or_create(
                slot_number=f"C{i:02d}",
                defaults={
                    "slot_type": "Car",
                    "is_occupied": False
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully created 20 Bike slots and 20 Car slots!"
            )
        )
