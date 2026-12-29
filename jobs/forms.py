from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import JobSearchPreference


class JobSearchPreferenceForm(forms.ModelForm):

    cities = forms.MultipleChoiceField(
        choices=JobSearchPreference.CITY_CHOICES,
        widget=forms.SelectMultiple,
        required=True
    )

    class Meta:
        model = JobSearchPreference
        fields = [
            'cities',
            'distance',
            'experience',
            'min_salary',
            'max_salary',
            'job_type',
            'keyword',
        ]
        
class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
        ]

        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email Address',
        }

        widgets = {
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email address'
            })
        }