from rest_framework import serializers

from .models import CustomEvent


class CustomEventSerializer(serializers.ModelSerializer):
    next_payment_amount = serializers.SerializerMethodField()
    next_payment_label = serializers.SerializerMethodField()
    balance_due = serializers.SerializerMethodField()

    class Meta:
        model = CustomEvent
        fields = [
            'id',
            'user',
            'title',
            'description',
            'event_type',
            'preferred_date',
            'alternative_dates',
            'guest_count',
            'budget_range',
            'location_preference',
            'special_requirements',
            'contact_number',
            'total_amount',
            'advance_amount',
            'mid_payment_amount',
            'final_payment_amount',
            'payment_status',
            'status',
            'admin_notes',
            'admin_response_at',
            'submitted_at',
            'next_payment_amount',
            'next_payment_label',
            'balance_due',
        ]
        read_only_fields = [
            'id',
            'user',
            'payment_status',
            'status',
            'admin_notes',
            'admin_response_at',
            'submitted_at',
        ]

    def get_next_payment_amount(self, obj):
        return obj.next_payment_amount

    def get_next_payment_label(self, obj):
        return obj.next_payment_label

    def get_balance_due(self, obj):
        return obj.balance_due
