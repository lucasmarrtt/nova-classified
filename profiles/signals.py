from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from . models import Profile 

##### Login With Google #####
from allauth.socialaccount.signals import pre_social_login
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile
import re

'''
# Criação do perfil
@receiver(post_save, sender=User)
def post_save_create_profile(sender, instance, created, **kwargs):
	#print('sender', sender)
	#print('instance', instance)
	if created:
		Profile.objects.create(user=instance)
'''

##### Login With Google #####
@receiver(pre_social_login)
def create_or_update_profile_from_google(request, sociallogin, **kwargs):
    if sociallogin.account.provider != 'google':
        return

    google_data = sociallogin.account.extra_data
    email = google_data.get('email', '')
    name = google_data.get('given_name', google_data.get('name', ''))

    if not email or '@' not in email:
        return

    username = re.sub(r'[^\w.@+-]', '', email.split('@')[0]).lower()[:150]

    try:
        user = sociallogin.user
        if not user.pk:
            user = User.objects.create_user(username=username, email=email)
            sociallogin.connect(request, user)
    except AttributeError:
        user = User.objects.create_user(username=username, email=email)
        sociallogin.connect(request, user)

    # Cria ou pega o Profile
    profile, created = Profile.objects.get_or_create(user=user)
    
    # Atualiza apenas se o profile acabou de ser criado
    if created:
        profile.name = name
        profile.email = email
        profile.save()