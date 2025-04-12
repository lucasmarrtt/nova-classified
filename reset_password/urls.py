from django.urls import path
from django.contrib.auth import views as auth_views
from reset_password import views

urlpatterns = [
    
    path('check-email/', views.check_email, name='check_email'),

    path("reset-password/", views.CustomPasswordResetView.as_view(), name="password-reset"),
    path("reset-password/send/", views.CustomPasswordResetDoneView.as_view(), name="reset-password-send"),
    path("reset-password-confirm/<uidb64>/<token>/", views.CustomPasswordResetConfirmView.as_view(), name="reset-password-confirm"),
    path("password-reset-successfully/", views.CustomPasswordResetCompleteView.as_view(), name="password-reset-successfully"),   
]


'''
    path("reset-password/", auth_views.PasswordResetView.as_view(
        template_name="password-reset-form.html",
        email_template_name="password_reset_email.html",
        subject_template_name="password_reset_subject.txt",
        success_url="/reset-password/send/"
    ), name="password-reset"),

    path("reset-password/send/", auth_views.PasswordResetDoneView.as_view(
        template_name="reset-password-send.html"
    ), name="reset-password-send"),

    path("reset-password-confirm/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="password-reset-confirm.html",
        success_url="/password-reset-successfully/"
    ), name="reset-password-confirm"),

    path("password-reset-successfully/", auth_views.PasswordResetCompleteView.as_view(
        template_name="password_reset_complete.html"
    ), name="password-reset-successfully"),
'''