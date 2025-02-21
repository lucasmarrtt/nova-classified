from cgitb import handler
from unicodedata import name
from django.urls import path, include 



from home import views 


urlpatterns = [
    #path('', views.index, name='index'),
    path('sign-up/', views.sign_up, name='sign-up'),
    path('sign-in/', views.sign_in, name='sign-in'),
    path('sign-out/', views.sign_out, name='sign-out'),
    path('profile/', views.profile, name='profle'),
    path('ad-detail-2/<int:id>/', views.ad_detail_2, name='ad-detail-2'),



    path('add-new-ad/', views.add_new_ad, name='add-new-ad'),
    #path('payment-ad-success', views.payment_ad_success, name='payment-ad-success'),
    path('ads/success/', views.checkout_success, name='checkout_success'),
    path('ads/cancel/', views.checkout_cancel, name='checkout_cancel'),
    path('stripe/webhook/', views.stripe_webhook, name='stripe_webhook'),

    path('ad-created/', views.ad_created, name='ad-created'),
    

    


    path('page-not-found/', views.page_not_found, name='page-not-found'),

    #path('.well-known/assetlinks.json', views.serve_assetlinks, name='.well-known/assetlinks.json'),

    path('privacy-policy/', views.privacy_policy, name='privacy-policy')




]
