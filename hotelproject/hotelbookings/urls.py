
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-booking/', views.add_booking, name='add_booking'),
    path('view-bookings/', views.view_bookings, name='view_bookings'),
    path('edit-booking/<int:id>/', views.edit_booking, name='edit_booking'),
    path('delete-booking/<int:id>/', views.delete_booking, name='delete_booking'),
]
