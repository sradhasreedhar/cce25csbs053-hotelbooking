
from django.shortcuts import render, redirect
from .models import Booking


def home(request):
    return render(request, 'home.html')


def add_booking(request):
    if request.method == 'POST':
        guest_name = request.POST.get('guest_name')
        room_number = request.POST.get('room_number')
        check_in_date = request.POST.get('check_in_date')
        phone = request.POST.get('phone')

        Booking.objects.create(
            guest_name=guest_name,
            room_number=room_number,
            check_in_date=check_in_date,
            phone=phone
        )

        return redirect('home')

    return render(request, 'add_booking.html')


def view_bookings(request):
    bookings = Booking.objects.all()

    return render(request, 'view_bookings.html', {
        'bookings': bookings
    })


def edit_booking(request, id):
    booking = Booking.objects.get(id=id)

    if request.method == 'POST':
        booking.guest_name = request.POST.get('guest_name')
        booking.room_number = request.POST.get('room_number')
        booking.check_in_date = request.POST.get('check_in_date')
        booking.phone = request.POST.get('phone')

        booking.save()
        return redirect('view_bookings')

    return render(request, 'edit_booking.html', {
        'booking': booking
    })


def delete_booking(request, id):
    booking = Booking.objects.get(id=id)
    booking.delete()

    return redirect('view_bookings')
