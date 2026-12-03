
from django import forms
from .models import EventRegistration


class RegistrationForm(forms.ModelForm):

    class Meta:
        model = EventRegistration
        fields = [
            'name',
            'email',
            'phone',
            'department',
            'event_name'
        ]
