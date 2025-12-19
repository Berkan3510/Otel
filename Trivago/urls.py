from django.urls import path
from block.views import hotel_list, hotel_detail, room_detail, booking_create

urlpatterns = [
    path("", hotel_list, name="hotel_list"),
    path("hotel/<int:hotel_id>/", hotel_detail, name="hotel_detail"),
    path("room/<int:room_id>/", room_detail, name="room_detail"),
    path("booking/<int:room_id>/", booking_create, name="booking_create"),
]
