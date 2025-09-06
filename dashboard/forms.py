from django import forms

class PartnerForm(forms.Form):
    name = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    email = forms.EmailField()
    city = forms.CharField(max_length=50)
    pincode = forms.CharField(max_length=10)

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "phone", "password1", "password2")

class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={"placeholder": "E-mail Id"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder": "Password"}))
