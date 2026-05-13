from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.core.exceptions import ValidationError


class Event(models.Model):
    EVENT_TYPES = [
        ('wedding', 'Wedding'),
        ('engagement', 'Engagement'),
        ('haldi_ceremony', 'Haldi Ceremony'),
        ('birthday', 'Birthday'),
        ('baby_shower', 'Baby Shower'),
        ('corporate', 'Corporate Event'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200, help_text="Event type name")
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='other', help_text="Type of event")
    description = models.TextField(help_text="Description of this event type")
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    base_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, help_text="Base price for this event type")

    def __str__(self):
        return self.title


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    booked_on = models.DateTimeField(auto_now_add=True)


class Gallery(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/', blank=True, null=True)
    video = models.FileField(upload_to='videos/', blank=True, null=True)

    # event_type = models.ForeignKey(Event, on_delete=models.SET_NULL, null=True, blank=True, related_name='gallery_images', help_text="Select the event type this image belongs to")
     
    event_type = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='gallery_items'
    )
    uploaded_at = models.DateTimeField(default=timezone.now)


    class Meta:
        ordering = ['-uploaded_at']


    def clean(self):
        if not self.image and not self.video:
            raise ValidationError("Upload either an image or a video.")
    
        if self.image and self.video:
            raise ValidationError("Upload only one: image OR video.")
    
        def __str__(self):
            return self.title


class CustomEvent(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
        ('modified', 'Modified - Needs User Confirmation'),
    ]

    total_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Total estimated cost for the event")
    advance_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Advance amount due from the customer")
    mid_payment_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Amount due before the event")
    final_payment_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, help_text="Final amount due after event completion")
    payment_status = models.CharField(
        max_length=20,
        choices=[
            ('not_paid', 'Awaiting Advance'),
            ('advance_paid', 'Advance Paid'),
            ('mid_paid', 'Mid Payment Paid'),
            ('completed', 'Completed'),
        ],
        default='not_paid'
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, help_text="Name for your specific event")

    @property
    def default_advance_amount(self):
        if self.total_amount is not None:
            return self.total_amount * 0.20
        return None

    @property
    def default_mid_payment_amount(self):
        if self.total_amount is not None:
            return self.total_amount * 0.30
        return None

    @property
    def default_final_payment_amount(self):
        if self.total_amount is not None:
            return self.total_amount * 0.50
        return None

    @property
    def next_payment_amount(self):
        if self.payment_status == 'not_paid':
            return self.advance_amount or self.default_advance_amount
        if self.payment_status == 'advance_paid':
            return self.mid_payment_amount or self.default_mid_payment_amount
        if self.payment_status == 'mid_paid':
            return self.final_payment_amount or self.default_final_payment_amount
        return None

    @property
    def next_payment_label(self):
        if self.payment_status == 'not_paid':
            return 'Advance Payment'
        if self.payment_status == 'advance_paid':
            return 'Mid Payment'
        if self.payment_status == 'mid_paid':
            return 'Final Payment'
        return 'No Payment Due'

    @property
    def balance_due(self):
        if self.total_amount is None:
            return None
        paid_amount = 0
        if self.payment_status in ['advance_paid', 'mid_paid', 'completed']:
            paid_amount += self.advance_amount or self.default_advance_amount or 0
        if self.payment_status in ['mid_paid', 'completed']:
            paid_amount += self.mid_payment_amount or self.default_mid_payment_amount or 0
        if self.payment_status == 'completed':
            paid_amount += self.final_payment_amount or self.default_final_payment_amount or 0
        return max(self.total_amount - paid_amount, 0)

    @property
    def payment_summary(self):
        if self.payment_status == 'not_paid':
            return 'Advance payment not completed.'
        if self.payment_status == 'advance_paid':
            return 'Advance paid. Event confirmed.'
        if self.payment_status == 'mid_paid':
            return 'Mid payment completed. Final payment pending.'
        if self.payment_status == 'completed':
            return 'All payments completed. Event settled.'
        return 'Payment pending.'

    description = models.TextField(help_text="Additional details about your event")
    event_type = models.CharField(max_length=100, blank=True, help_text="Event type, e.g., Wedding, Birthday, Corporate")
    preferred_date = models.DateField()
    alternative_dates = models.CharField(max_length=200, blank=True, help_text="Comma-separated alternative dates")
    guest_count = models.PositiveIntegerField()
    budget_range = models.CharField(max_length=50, help_text="e.g., $500-$1000, $1000-$5000, etc.")
    location_preference = models.TextField(blank=True)
    special_requirements = models.TextField(blank=True)
    contact_number = models.CharField(max_length=15)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(blank=True, help_text="Admin recommendations or rejection reasons")
    admin_response_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.title} - {self.user.username} ({self.status})"


class Feedback(models.Model):
    custom_event = models.OneToOneField(
        CustomEvent,
        on_delete=models.CASCADE,
        related_name='feedback'
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(
        choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')]
    )
    comments = models.TextField(help_text='Share your event experience with us')
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"Feedback for {self.custom_event.title} by {self.user.username}"
    
    