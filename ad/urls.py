from django.urls import path 
from . import views

urlpatterns = [
    #path('', views.ad_home, name='ad_home'),
    path('ad-detail/<slug:slug>/', views.ad_detail, name='ad-detail'),
    path('ad-list/', views.ad_list, name='ad-list'),
]


