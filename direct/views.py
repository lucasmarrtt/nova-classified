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

# Usar  Server-Sent Events (SSE) em vez de Fetch  Polling


@login_required
def message(request):
    current_user = request.user
    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    if conversation_threads:
        first_thread = conversation_threads[0]
        active_chat_user = first_thread['user'].username

        # Busca as mensagens da conversa ativa para exibição (SEM marcar como lidas)
        conversation_messages = Message.objects.filter(
            Q(sender=current_user, recipient=first_thread['user']) |
            Q(sender=first_thread['user'], recipient=current_user),
            user=current_user
        ).order_by('date')

        context = {
            'directs': conversation_messages,        # Mensagens da conversa ativa
            'messages': conversation_threads,         # Lista de conversas
            'active_direct': active_chat_user,         # Quem está ativo no momento
        }

        template = loader.get_template('message.html')
        return HttpResponse(template.render(context, request))

    return render(request, 'message.html')


@login_required
def message_detail(request, username):
    current_user = request.user

    # Garante que o usuário existe
    try:
        target_user = User.objects.get(username=username)
    except User.DoesNotExist:
        return HttpResponse("Usuário não encontrado.", status=404)

    # Lista de conversas para a sidebar
    conversation_threads = Message.get_conversation_summaries(for_user=current_user)

    # Busca mensagens trocadas (só as visíveis para o current_user)
    conversation_messages = Message.objects.filter(
        Q(sender=current_user, recipient=target_user) | 
        Q(sender=target_user, recipient=current_user),
        user=current_user
    ).order_by('date')

    # Marca como lidas APENAS as mensagens recebidas pelo current_user
    conversation_messages.filter(sender=target_user, recipient=current_user, is_read=False).update(is_read=True)

    # Atualiza a contagem de não lidas na lista de conversas
    for thread in conversation_threads:
        if thread['user'].username == username:
            thread['unread'] = 0

    context = {
        'directs': conversation_messages,
        'messages': conversation_threads,
        'active_direct': target_user,
    }

    template = loader.get_template('message-detail.html')
    return HttpResponse(template.render(context, request))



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


@login_required
def check_unread_messages(request):
    unread_count = 0
    if request.user.is_authenticated:
        unread_count = Message.objects.filter(user=request.user, is_read=False).count()

    return {'directs_count': unread_count}