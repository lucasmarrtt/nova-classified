from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseBadRequest
from django.template import loader
from django.contrib.auth.models import User
from .models import Message
from django.views.decorators.http import require_GET
from django.db.models import Q
from django.urls import reverse
from django.http import JsonResponse
from django.core.serializers import serialize
from datetime import timedelta
from django.utils import timezone


@login_required
def message(request):
    current_user = request.user
    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    if conversation_threads:
        first_thread = conversation_threads[0]
        active_chat_user = first_thread['user'].username

        # Pega todas as mensagens da conversa ativa (enviadas ou recebidas)
        conversation_messages = Message.objects.filter(
            Q(sender=current_user, recipient=first_thread['user']) |
            Q(sender=first_thread['user'], recipient=current_user)
        ).order_by('date')

        # Marca como lidas as mensagens recebidas
        conversation_messages.filter(recipient=current_user, is_read=False).update(is_read=True)

        # Atualiza a contagem de não lidas nos threads
        for thread in conversation_threads:
            if thread['user'].username == active_chat_user:
                thread['unread'] = 0

        context = {
            'directs': conversation_messages,        # Todas as mensagens da conversa ativa
            'messages': conversation_threads,        # Lista de todas as conversas
            'active_direct': active_chat_user,       # Usuário da conversa atual
        }

        template = loader.get_template('message.html')
        return HttpResponse(template.render(context, request))

    return render(request, 'message.html')


# Fetch View 
@login_required
def fetch_messages(request):
    current_user = request.user
    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    threads_data = []

    for thread in conversation_threads:
        threads_data.append({
            'username': thread['user'].username,
            'avatar': thread['user'].profile.avatar.url if thread['user'].profile.avatar else 'https://cdn.goenhance.ai/user/2024/07/19/c0c1400b-abc2-4541-a849-a7e4f361d28d_0.jpg',
            'name': thread['user'].profile.name if thread['user'].profile.name else thread['user'].username,
            'body': thread['body'],
            'is_read': thread['is_read'],
            'unread': thread['unread']
        })

    return JsonResponse({'messages': threads_data})


'''
@login_required
def message_detail(request, username):
    current_user = request.user
    target_user = User.objects.get(username=username)

    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    conversation_messages = Message.objects.filter(
        Q(sender=current_user, recipient=target_user) | 
        Q(sender=target_user, recipient=current_user)
    ).order_by('date')
    
    conversation_messages.update(is_read=True)

    for thread in conversation_threads:
        if thread['user'].username == username:
            thread['unread'] = 0

    context = {
        'directs': conversation_messages,
        'messages': conversation_threads,
        'active_direct': username,
    }

    template = loader.get_template('message-detail.html')
    return HttpResponse(template.render(context, request))
'''

@login_required
def message_detail(request, username):
    current_user = request.user
    target_user = User.objects.get(username=username)  # Esse é o objeto User real

    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    conversation_messages = Message.objects.filter(
        Q(sender=current_user, recipient=target_user) | 
        Q(sender=target_user, recipient=current_user)
    ).order_by('date')
    
    conversation_messages.update(is_read=True)

    for thread in conversation_threads:
        if thread['user'].username == username:
            thread['unread'] = 0

    context = {
        'directs': conversation_messages,
        'messages': conversation_threads,
        'active_direct': target_user,  # <<<< AGORA PASSA O OBJETO USER
    }

    template = loader.get_template('message-detail.html')
    return HttpResponse(template.render(context, request))


# fETCH 
@login_required
def fetch_direct_messages(request, username):
    current_user = request.user
    target_user = User.objects.get(username=username)

    # Filtra as mensagens onde o current_user é o "dono" (user)
    messages = Message.objects.filter(
        user=current_user,  # Filtro nomeado primeiro
        sender__in=[current_user, target_user],  # Substituímos Q por filtros mais simples
        recipient__in=[current_user, target_user]
    ).order_by('date')

    # Marca como lidas as mensagens recebidas
    messages.filter(recipient=current_user, is_read=False).update(is_read=True)

    messages_data = []
    for msg in messages:
        messages_data.append({
            'sender': msg.sender.username,
            'body': msg.body,
            'date': msg.date.strftime('%d/%m/%Y %H:%M'),
            'is_sender': msg.sender == current_user,
        })

    return JsonResponse({'messages': messages_data})  


@login_required
def send_message(request):
    sender_user = request.user
    recipient_username = request.POST.get('to_user')
    message_body = request.POST.get('body')

    if request.method == 'POST':
        recipient_user = User.objects.get(username=recipient_username)
        Message.send_private_message(sender_user, recipient_user, message_body)
        return redirect(reverse('message-detail', kwargs={'username': recipient_username}))
    
    return HttpResponseBadRequest()


@login_required
def new_message(request, username):
    sender_user = request.user
    default_message_body = 'Hi, I would like to know more about your services...'

    try:
        recipient_user = User.objects.get(username=username)
    except User.DoesNotExist:
        return redirect('message')

    # Prevents him from sending a message to himself.
    if sender_user == recipient_user:
        return redirect('/profile')

    if sender_user != recipient_user:
        Message.send_private_message(sender_user, recipient_user, default_message_body)

    return redirect(reverse('message-detail', kwargs={'username': username}))


def check_unread_messages(request):
    unread_count = 0
    if request.user.is_authenticated:
        unread_count = Message.objects.filter(user=request.user, is_read=False).count()

    return {'directs_count': unread_count}
