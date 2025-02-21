from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import UserAd



class RegisterUserForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class FreeUserAdForm(forms.ModelForm):
    class Meta:
        model = UserAd
        fields = ['image_01', 'image_02', 'image_03', 'title', 'description', 'zipcode', 'state', 'city', 'phone']  # Não incluímos o campo 'user'


class UserAdForm(forms.ModelForm):
    class Meta:
        model = UserAd
        fields = ['image_01', 'image_02', 'image_03', 'title', 'category', 'description', 'zipcode', 'state', 'city', 'phone']  # Não incluímos o campo 'user'
