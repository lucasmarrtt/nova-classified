from django.urls import path 
from . import views

urlpatterns = [
    path('message/', views.message, name='message'),
    path('fetch-messages/', views.fetch_messages, name='fetch-messages'),

    path('message-detail/<username>/', views.message_detail, name='message-detail'),
    path('messages/fetch/<str:username>/', views.fetch_direct_messages, name='fetch-direct-messages'),



    path('send-message/', views.send_message, name='send-message'),
    path('new-message/<username>/', views.new_message, name='new-message'),
]


        



