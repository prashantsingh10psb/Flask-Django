from django import forms
from .models import ExamForm


class ExamFormForm(forms.ModelForm):
    class Meta:
        model = ExamForm
        fields = ['full_name', 'course', 'year', 'address', 'phone_number']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
                'class': 'form-input'
            }),
            'course': forms.TextInput(attrs={
                'placeholder': 'e.g. B.Tech Computer Science',
                'class': 'form-input'
            }),
            'year': forms.Select(attrs={
                'class': 'form-input'
            }),
            'address': forms.Textarea(attrs={
                'placeholder': 'Enter your full address',
                'class': 'form-input',
                'rows': 3
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'e.g. +91 98765 43210',
                'class': 'form-input'
            }),
        }
        labels = {
            'full_name': 'Full Name',
            'course': 'Course',
            'year': 'Year',
            'address': 'Address',
            'phone_number': 'Phone Number',
        }
