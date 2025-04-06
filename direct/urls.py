from django.urls import path 
from . import views

urlpatterns = [
    path('message/', views.message, name='message'),


    path('message-detail/<username>/', views.message_detail, name='message-detail'),
    



    path('send-message/', views.send_message, name='send-message'),
    path('new-message/<username>/', views.new_message, name='new-message'),
]


        



