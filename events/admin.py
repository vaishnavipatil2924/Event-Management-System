
from django.contrib import admin
from .models import Event, Booking, Gallery, CustomEvent, Feedback
from django.utils import timezone
from django.contrib import messages


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'base_price')
    list_filter = ('base_price',)
    search_fields = ('title', 'description')
    readonly_fields = ('id',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'booked_on')
    list_filter = ('booked_on', 'event')
    search_fields = ('user__username', 'event__title')
    readonly_fields = ('booked_on',)


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'uploaded_at')
    list_filter = ('event_type', 'uploaded_at')
    search_fields = ('title', 'event_type__title')
    readonly_fields = ('uploaded_at',)
    fieldsets = (
        ('Image Info', {
            'fields': ('title', 'image','video'),
            'description': 'Upload an image or video for the gallery. You can also provide a title for better organization.'
        }),
        ('Event Association', {
            'fields': ('event_type',),
            'description': 'Select the event type this image belongs to'
        }),
        ('Metadata', {
            'fields': ('uploaded_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(CustomEvent)
class CustomEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'preferred_date', 'status', 'submitted_at')
    list_filter = ('status', 'preferred_date', 'submitted_at')
    search_fields = ('title', 'user__username', 'description')
    readonly_fields = ('submitted_at', 'user')
    date_hierarchy = 'submitted_at'

    fieldsets = (
        ('Event Request Info', {
            'fields': ('user', 'submitted_at')
        }),
        ('Event Details', {
            'fields': ('title', 'description', 'event_type', 'preferred_date',
                      'alternative_dates', 'guest_count', 'budget_range')
        }),
        ('Location & Requirements', {
            'fields': ('location_preference', 'special_requirements', 'contact_number')
        }),
        ('Admin Actions', {
            'fields': (
                'status',
                'total_amount',
                'advance_amount',
                'mid_payment_amount',
                'final_payment_amount',
                'payment_status',
                'admin_notes',
                'admin_response_at'
            ),
            'classes': ('collapse',)
        }),
    )

    actions = ['approve_requests', 'reject_requests', 'mark_pending']

    def approve_requests(self, request, queryset):
        updated = queryset.update(
            status='approved',
            admin_response_at=timezone.now()
        )
        self.message_user(
            request,
            f'Successfully approved {updated} custom event request(s).',
            messages.SUCCESS
        )
    approve_requests.short_description = "Approve selected custom event requests"

    def reject_requests(self, request, queryset):
        updated = queryset.update(
            status='rejected',
            admin_response_at=timezone.now()
        )
        self.message_user(
            request,
            f'Successfully rejected {updated} custom event request(s).',
            messages.SUCCESS
        )
    reject_requests.short_description = "Reject selected custom event requests"

    def mark_pending(self, request, queryset):
        updated = queryset.update(status='pending')
        self.message_user(
            request,
            f'Marked {updated} custom event request(s) as pending.',
            messages.INFO
        )
    mark_pending.short_description = "Mark selected requests as pending"

    def save_model(self, request, obj, form, change):
        if change and 'status' in form.changed_data:
            obj.admin_response_at = timezone.now()
        super().save_model(request, obj, form, change)


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('custom_event', 'user', 'rating', 'submitted_at')
    list_filter = ('rating', 'submitted_at')
    search_fields = ('custom_event__title', 'user__username', 'comments')
    readonly_fields = ('submitted_at',)

