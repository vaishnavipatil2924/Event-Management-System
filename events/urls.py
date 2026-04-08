from django.urls import path
from django.contrib.auth.views import LogoutView
from django.contrib.auth.views import LoginView

from .views import *

urlpatterns = [
    path('Home/', home, name="Home"),
    path('login/', LoginView.as_view(template_name='registration/login.html', redirect_authenticated_user=False), name='login'),
    path('logout/', LogoutView.as_view(next_page='Home'), name='logout'),
    path('events/', events_list, name='events_list'),
    path('book-custom/', book_custom_event, name='book_custom_event'),
    path('my-bookings/', my_bookings, name='my_bookings'),
    path('gallery/', gallery, name='gallery'),
    path('register/', register, name='register'),

]