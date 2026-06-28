from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import UserAd
from django.contrib.auth.models import User
from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError


'''
class RegisterUserForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
'''

class RegisterUserForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].lower()

        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("Este e-mail já está cadastrado.")

        return email

    def save(self, commit=True):
        user = super().save(commit=False)

        email = self.cleaned_data["email"].lower()

        user.email = email
        user.username = email  # username passa a ser o email

        if commit:
            user.save()

        return user

class FreeUserAdForm(forms.ModelForm):
    class Meta:
        model = UserAd
        fields = ['image_01', 'image_02', 'image_03', 'title', 'description', 'zipcode', 'state', 'city', 'phone']  # Não incluímos o campo 'user'


class UserAdForm(forms.ModelForm):
    class Meta:
        model = UserAd
        fields = ['image_01', 'image_02', 'image_03', 'title', 'category', 'description', 'zipcode', 'state', 'city', 'phone']  # Não incluímos o campo 'user'


