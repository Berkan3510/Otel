from django.shortcuts import render, redirect, get_object_or_404
from block.models import Room, Booking

def booking_create(request, room_id):
    room = get_object_or_404(Room, id=room_id, is_active=True)

    if request.method == "POST":
        Booking.objects.create(
            room=room,
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
        )
        return redirect("hotel_list")

    return render(request, "booking/booking_create.html", {
        "room": room
    })
