from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from django.db.models import Q
from math import ceil

from .models import ParkingSlot, ParkingRecord


# =========================
# LOGIN
# =========================

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "login.html")


# =========================
# DASHBOARD
# =========================

@login_required
def dashboard(request):
    slots = ParkingSlot.objects.all().order_by("slot_number")
    records = ParkingRecord.objects.all().order_by("-entry_time")

    total_slots = slots.count()
    occupied_slots = slots.filter(status="Occupied").count()
    free_slots = slots.filter(status="Free").count()

    active_records = records.filter(is_active=True)
    today_records = records.filter(entry_time__date=timezone.localdate())

    context = {
        "slots": slots,
        "records": records,
        "active_records": active_records,
        "today_records": today_records,
        "total_slots": total_slots,
        "occupied_slots": occupied_slots,
        "free_slots": free_slots,
        "vehicles_today": today_records.count(),
    }

    return render(request, "index.html", context)


# =========================
# PARKING SLOTS
# =========================

@login_required
def slots_view(request):
    return redirect("dashboard")


# =========================
# VEHICLE ENTRY
# =========================

@login_required
def entry_view(request):

    if request.method == "POST":

        vehicle_number = request.POST.get("vehicle_number", "").strip().upper()
        vehicle_type = request.POST.get("vehicle_type", "").strip()

        if not vehicle_number or not vehicle_type:
            messages.error(request, "Please enter vehicle details.")
            return redirect("dashboard")

        if vehicle_type not in ["Car", "Bike"]:
            messages.error(request, "Invalid vehicle type.")
            return redirect("dashboard")

        # Check duplicate active vehicle
        if ParkingRecord.objects.filter(
            vehicle_number=vehicle_number,
            is_active=True
        ).exists():

            messages.error(request, "Vehicle is already parked.")
            return redirect("dashboard")

        # Find free slot
        slot = ParkingSlot.objects.filter(
            slot_type=vehicle_type,
            status="Free"
        ).first()

        if not slot:
            messages.error(request, f"No free slots available for {vehicle_type}.")
            return redirect("dashboard")

        try:
            with transaction.atomic():

                ParkingRecord.objects.create(
                    vehicle_number=vehicle_number,
                    vehicle_type=vehicle_type,
                    slot=slot,
                    is_active=True
                )

                slot.status = "Occupied"
                slot.save()

            messages.success(
                request,
                f"{vehicle_number} successfully parked in {slot.slot_number}."
            )

        except Exception as e:
            messages.error(request, f"Vehicle entry failed: {str(e)}")

    return redirect("dashboard")

# =========================
# VEHICLE EXIT
# =========================

@login_required
def exit_view(request):
    if request.method == "POST":

        vehicle_number = request.POST.get("vehicle_number", "").strip().upper()

        if not vehicle_number:
            messages.error(request, "Please enter the vehicle number.")
            return redirect("dashboard")

        record = ParkingRecord.objects.filter(
            vehicle_number=vehicle_number,
            is_active=True
        ).first()

        if record is None:
            messages.error(request, "Active parking record not found.")
            return redirect("dashboard")

        # Calculate parking duration
        exit_time = timezone.now()

        total_seconds = (exit_time - record.entry_time).total_seconds()
        duration_hours = max(1, ceil(total_seconds / 3600))

        # Fee calculation
        if duration_hours == 1:
            amount = 20
        else:
            amount = 20 + (duration_hours - 1) * 10

        amount = min(amount, 100)

        with transaction.atomic():

            record.exit_time = exit_time
            record.duration_hours = round(total_seconds / 3600, 2)
            record.amount = amount
            record.is_active = False
            record.save()

            record.slot.status = "Free"
            record.slot.save()

        messages.success(
            request,
            f"Vehicle exited successfully. Duration: {duration_hours} hour(s). Parking fee: ₹{amount}."
        )

    return redirect("dashboard")


# =========================
# VEHICLE RECORDS
# =========================

@login_required
def records_view(request):
    records = ParkingRecord.objects.all().order_by("-entry_time")

    search_query = request.GET.get("search", "")

    if search_query:
        records = records.filter(
            Q(vehicle_number__icontains=search_query)
            | Q(vehicle_type__icontains=search_query)
        )

    return render(
        request,
        "index.html",
        {
            "records": records,
            "slots": ParkingSlot.objects.all().order_by("slot_number"),
        }
    )


# =========================
# LOGOUT
# =========================

@login_required
def logout_view(request):
    logout(request)
    return redirect("login")

    # =========================
# DASHBOARD API
# =========================

@login_required
def dashboard_api(request):

    slots = ParkingSlot.objects.all()
    records = ParkingRecord.objects.all().order_by("-entry_time")

    total_slots = slots.count()
    occupied_slots = slots.filter(status="Occupied").count()
    free_slots = slots.filter(status="Free").count()

    today_records = records.filter(entry_time__date=timezone.localdate())

    data = {
        "total_slots": total_slots,
        "occupied_slots": occupied_slots,
        "free_slots": free_slots,
        "vehicles_today": today_records.count(),
        "records": [
            {
                "vehicle_number": record.vehicle_number,
                "vehicle_type": record.vehicle_type,
                "slot_number": record.slot.slot_number,
                "entry_time": record.entry_time.strftime("%Y-%m-%d %H:%M"),
                "is_active": record.is_active,
                "amount": float(record.amount),
            }
            for record in records[:20]
        ],
    }

    from django.http import JsonResponse
    return JsonResponse(data)
    # =========================
# TEMPORARY ACCOUNT CREATION
# =========================

def temporary_create_account(request):
    from django.contrib.auth.models import User

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            return render(request, "temporary_signup.html")

        if User.objects.filter(username=username).exists():
            return render(request, "temporary_signup.html", {
                "error": "Username already exists."
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return render(request, "temporary_signup.html", {
            "success": "Account created successfully! You can now login."
        })

    return render(request, "temporary_signup.html")