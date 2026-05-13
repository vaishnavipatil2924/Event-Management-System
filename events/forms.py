from django import forms
from .models import CustomEvent, Feedback


class CustomEventForm(forms.ModelForm):
    class Meta:
        model = CustomEvent
        fields = [
            'title', 'description', 'event_type', 'preferred_date',
            'alternative_dates', 'guest_count', 'budget_range',
            'location_preference', 'special_requirements', 'contact_number'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., My Dream Wedding'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe your vision for the event...'
            }),
            'event_type': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Wedding, Birthday, Corporate Event'
            }),
            'preferred_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'alternative_dates': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 2024-05-15, 2024-05-22'
            }),
            'guest_count': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'placeholder': 'Number of guests'
            }),
            'budget_range': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., $1000-$5000'
            }),
            'location_preference': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Preferred location or venue type...'
            }),
            'special_requirements': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Any special requirements, themes, or preferences...'
            }),
            'contact_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your contact number'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make all fields optional initially
        for field in self.fields:
            if field not in ['customize_own']:
                self.fields[field].required = False

    def clean(self):
        cleaned_data = super().clean()
        customize_own = cleaned_data.get('customize_own')

       
       

        if customize_own:
            # Make required fields required when customizing
            required_fields = ['title', 'description', 'event_type', 'preferred_date',
                             'guest_count', 'budget_range', 'contact_number']
            for field in required_fields:
                if not cleaned_data.get(field):
                    self.add_error(field, f"This field is required when customizing your event.")

        return cleaned_data


class FeedbackForm(forms.ModelForm):
    rating = forms.ChoiceField(
        choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')],
        widget=forms.RadioSelect(attrs={'class': 'rating-radio'})
    )
    comments = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Tell us what you liked or what we can improve...'
        }),
        required=True,
        label='Feedback'
    )

    class Meta:
        model = Feedback
        fields = ['rating', 'comments']
