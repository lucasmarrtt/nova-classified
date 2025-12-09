from cgitb import handler
from unicodedata import name
from django.urls import path, include 
from home import views 


urlpatterns = [
    path('', views.index, name='index'),
    path('api/ads/', views.load_ads, name='load_ads'),
    
    path('pricing/', views.pricing, name='pricing'),
    path('sign-up/', views.sign_up, name='sign-up'),
    path('sign-in/', views.sign_in, name='sign-in'),

    path('login-in-google/', views.login_in_google, name='login-in-google'),

    path('sign-out/', views.sign_out, name='sign-out'),
    path('profile/', views.profile, name='profile'),
    path('support/', views.support, name='support'),

    path('ad-detail-2/<slug:slug>/', views.ad_detail_2, name='ad-detail-2'),
    
    path('add-new-ad/', views.add_new_ad, name='add-new-ad'),
    path('update-ad/<int:ad_id>/', views.update_ad, name='update-ad'),
    path('buy-coins/', views.buy_coins, name='buy_coins'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('payment-cancel/', views.payment_cancel, name='payment_cancel'),
    path('stripe-webhook', views.stripe_webhook, name='stripe_webhook'),

    path('ad-created/', views.ad_created, name='ad-created'),


    path('page-not-found/', views.page_not_found, name='page-not-found'),

    
    path('settings/', views.settings, name='settings'),
    path('privacy-policy/', views.privacy_policy, name='privacy-policy'),




]
