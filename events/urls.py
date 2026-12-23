from django.urls import path
from django.contrib.auth.views import LogoutView
from django.contrib.auth.views import LoginView

from .views import *


urlpatterns = [
    path("admin/",admin.site.urls),
    path('Home/', home, name="Home"),
    path('login/', LoginView.as_view(template_name='registration/login.html', redirect_authenticated_user=False), name='login'),
    path('logout/', LogoutView.as_view(next_page='Home'), name='logout'),
    path('events/', events_list, name='events_list'),
    path('book-custom/', book_custom_event, name='book_custom_event'),
    path('my-bookings/', my_bookings, name='my_bookings'),
    path('feedback/<int:event_id>/', submit_feedback, name='submit_feedback'),
    path('gallery/', gallery, name='gallery'),
    path('register/', register, name='register'),
    path('pay/<int:event_id>/', create_payment, name='create_payment'),
    path('pay/<int:event_id>/verify/', verify_payment, name='verify_payment'),
    path('payment-success/<int:event_id>/', payment_success, name='payment_success'),
]
