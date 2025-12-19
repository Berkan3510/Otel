from django.shortcuts import render, get_object_or_404
from block.models import Hotel

def hotel_list(request):
    hotels = Hotel.objects.filter(is_active=True)
    return render(request, "hotel/hotel_list.html", {
        "hotels": hotels
    })


def hotel_detail(request, hotel_id):
    hotel = get_object_or_404(Hotel, id=hotel_id, is_active=True)
    return render(request, "hotel/hotel_detail.html", {
        "hotel": hotel
    })
