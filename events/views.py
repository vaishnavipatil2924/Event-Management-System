import json
from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect
from django.http import JsonResponse
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.conf import settings

from .models import Gallery, CustomEvent, Event, Feedback
from .forms import CustomEventForm, FeedbackForm

try:
    import razorpay
except ImportError:
    razorpay = None


def get_razorpay_client():
    if razorpay is None:
        raise ImportError("The razorpay package is required. Install it with pip install razorpay")
    return razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


def home(request):
    feedbacks = Feedback.objects.filter(
        Q(custom_event__payment_status='completed') | Q(custom_event__status='completed')
    ).select_related('custom_event')[:3]
    return render(request, "events/home.html", {
        'feedbacks': feedbacks
    })


def events_list(request):
    event_types = Event.objects.all()
    events_with_images = []
    for event in event_types:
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
    custom_events = list(CustomEvent.objects.filter(user=request.user).order_by('-submitted_at'))
    feedbacks = Feedback.objects.filter(custom_event__in=custom_events)
    feedback_map = {feedback.custom_event_id: feedback for feedback in feedbacks}
    for event in custom_events:
        event.feedback_obj = feedback_map.get(event.id)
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
    return redirect('login')


def login_view(request):
    return render(request, 'registration/login.html')


@login_required
def create_payment(request, event_id):
    event = get_object_or_404(CustomEvent, id=event_id, user=request.user)

    if event.status not in ['approved', 'confirmed']:
        messages.warning(request, 'Your event request must be approved before payment.')
        return redirect('my_bookings')

    if event.payment_status == 'completed':
        messages.info(request, 'All payments are already completed.')
        return redirect('my_bookings')

    amount = event.next_payment_amount
    payment_label = event.next_payment_label

    if not amount or amount <= 0:
        messages.error(request, 'The payment amount is not configured. Please contact support.')
        return redirect('my_bookings')

    try:
        client = get_razorpay_client()
        payment_order = client.order.create({
            'amount': int(amount * 100),
            'currency': 'INR',
            'receipt': f'customevent_{event.id}',
            'payment_capture': '1',
            'notes': {
                'event_id': str(event.id),
                'user': request.user.username,
                'payment_stage': payment_label,
            }
        })
    except Exception as exc:
        messages.error(request, f'Could not create payment order: {exc}')
        return redirect('my_bookings')

    return render(request, 'events/payment_page.html', {
        'payment': payment_order,
        'event': event,
        'payment_label': payment_label,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
    })


@login_required
def verify_payment(request, event_id):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST request required.'}, status=405)

    event = get_object_or_404(CustomEvent, id=event_id, user=request.user)

    if event.status not in ['approved', 'confirmed'] or event.payment_status == 'completed':
        return JsonResponse({'error': 'Payment cannot be verified for this request.'}, status=400)

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    payment_id = payload.get('razorpay_payment_id')
    order_id = payload.get('razorpay_order_id')
    signature = payload.get('razorpay_signature')

    if not all([payment_id, order_id, signature]):
        return JsonResponse({'error': 'Missing payment parameters.'}, status=400)

    try:
        client = get_razorpay_client()
        client.utility.verify_payment_signature({
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature,
        })
    except Exception as exc:
        return JsonResponse({'error': f'Payment verification failed: {exc}'}, status=400)

    if event.payment_status == 'not_paid':
        event.payment_status = 'advance_paid'
        event.status = 'confirmed'
    elif event.payment_status == 'advance_paid':
        event.payment_status = 'mid_paid'
    elif event.payment_status == 'mid_paid':
        event.payment_status = 'completed'
        event.status = 'completed'
    else:
        return JsonResponse({'error': 'Invalid payment stage.'}, status=400)

    event.save(update_fields=['payment_status', 'status'])
    redirect_url = reverse('submit_feedback', args=[event.id]) if event.payment_status == 'completed' else reverse('my_bookings')
    return JsonResponse({'success': True, 'redirect_url': redirect_url})


@login_required
def submit_feedback(request, event_id):
    event = get_object_or_404(CustomEvent, id=event_id, user=request.user)

    if not (event.payment_status == 'completed' or event.status == 'completed'):
        messages.warning(request, 'Feedback is available once your event is completed.')
        return redirect('my_bookings')

    try:
        feedback = Feedback.objects.get(custom_event=event)
    except Feedback.DoesNotExist:
        feedback = None

    if request.method == 'POST':
        form = FeedbackForm(request.POST, instance=feedback)
        if form.is_valid():
            feedback_obj = form.save(commit=False)
            feedback_obj.user = request.user
            feedback_obj.custom_event = event
            feedback_obj.save()
            messages.success(request, 'Thank you! Your feedback has been submitted.')
            return redirect('my_bookings')
    else:
        form = FeedbackForm(instance=feedback)

    return render(request, 'events/feedback_form.html', {
        'form': form,
        'event': event,
        'feedback': feedback,
    })


@login_required
def payment_success(request, event_id):
    event = get_object_or_404(CustomEvent, id=event_id, user=request.user)
    event.payment_status = 'advance_paid'
    event.status = 'confirmed'
    event.save(update_fields=['payment_status', 'status'])
    return redirect('my_bookings')
