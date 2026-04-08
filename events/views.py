# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Gallery, CustomEvent, Event
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import CustomEventForm

def home(request):
    return render(request, "events/home.html")

def events_list(request):
    event_types = Event.objects.all()
    events_with_images = []
    for event in event_types:
        # Get up to 3 images for this event type
        images = Gallery.objects.filter(event_type=event)[:3]
        events_with_images.append({
            'event': event,
            'images': images
        })
    return render(request, 'events/events_list.html', {
        'events_with_images': events_with_images
    })

@login_required(login_url='login')
def my_bookings(request):
    custom_events = CustomEvent.objects.filter(user=request.user)
    return render(request, 'events/my_bookings.html', {
        'custom_events': custom_events
    })

def gallery(request):
    images = Gallery.objects.all()
    return render(request, 'events/gallery.html', {'images': images})

@login_required(login_url='login')
def book_custom_event(request):
    if request.method == 'POST':
        form = CustomEventForm(request.POST)
        if form.is_valid():
            custom_event = form.save(commit=False)
            custom_event.user = request.user
            custom_event.save()
            messages.success(request, 'Your custom event request has been submitted! We will review it and get back to you soon.')
            return redirect('my_bookings')
    else:
        form = CustomEventForm()

    return render(request, 'events/book_custom_event.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Shri Datt Events.')
            return redirect('Home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def logout_view(request):
    logout(request)
    return render(request, 'registration/login.html')

def login_view(request):
    return render(request, 'registration/login.html')


