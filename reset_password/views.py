from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.models import User

# Create your views here.

def check_email(request):
    email = request.GET.get('email', '')
    exists = User.objects.filter(email=email).exists()
    return JsonResponse({'exists': exists})


from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from .utils import AnonymousRequiredMixin

class CustomPasswordResetView(AnonymousRequiredMixin, PasswordResetView):
    template_name = "password-reset-form.html"
    email_template_name = "password_reset_email.html"
    subject_template_name = "password_reset_subject.txt"
    success_url = "/reset-password/send/"

class CustomPasswordResetDoneView(AnonymousRequiredMixin, PasswordResetDoneView):
    template_name = "reset-password-send.html"

class CustomPasswordResetConfirmView(AnonymousRequiredMixin, PasswordResetConfirmView):
    template_name = "password-reset-confirm.html"
    success_url = "/password-reset-successfully/"

class CustomPasswordResetCompleteView(AnonymousRequiredMixin, PasswordResetCompleteView):
    template_name = "password_reset_complete.html"