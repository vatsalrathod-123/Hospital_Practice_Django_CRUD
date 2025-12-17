from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import Patient

class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)
    
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'department', 'date_of_admission']