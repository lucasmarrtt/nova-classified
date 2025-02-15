from django.urls import path 
from . import views

urlpatterns = [
    path('inbox/', views.inbox, name='inbox' ),
    path('inbox/<username>', views.directs, name='directs'),
    path('send-direct/', views.send_direct, name='send-direct'),
    path('new/<username>',  views.new_conversation, name='new'),    
]

        



