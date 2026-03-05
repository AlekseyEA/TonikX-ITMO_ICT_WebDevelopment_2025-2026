from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'hotelsales'

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='hotelsales/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='hotelsales:home'), name='logout'),
    path('hotel/<int:hotel_id>/', views.hotel_detail, name='hotel_detail'),
    path('book/<int:room_type_id>/', views.booking_create, name='booking_create'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('booking/<int:booking_id>/review/', views.add_review, name='add_review'),
    path('booking/<int:booking_id>/edit/', views.edit_booking, name='edit_booking'),
    path('recent-guests/', views.recent_guests, name='recent_guests'),
]
