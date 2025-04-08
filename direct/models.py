from django.db import models
from django.contrib.auth.models import User
from django.db.models import Max
from django.db.models import Q
from django.db.models import F, Case, When, Value, IntegerField

class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='message_owner')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    body = models.TextField(max_length=100, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    @staticmethod
    def send_private_message(sender_user, recipient_user, message_body):
        sender_copy = Message(
            user=sender_user,
            sender=sender_user,
            recipient=recipient_user,
            body=message_body,
            is_read=True
        )
        sender_copy.save()

        recipient_copy = Message(
            user=recipient_user,
            sender=sender_user,
            recipient=recipient_user,
            body=message_body
        )
        recipient_copy.save()

        return sender_copy

    @staticmethod
    @staticmethod
    def get_conversation_summaries(for_user):
        conversation_list = []

        latest_messages = (
            Message.objects.filter(Q(sender=for_user) | Q(recipient=for_user))
            .annotate(
                user1=Case(
                    When(sender_id__lt=F('recipient_id'), then=F('sender_id')),
                    default=F('recipient_id'),
                    output_field=IntegerField()
                ),
                user2=Case(
                    When(sender_id__lt=F('recipient_id'), then=F('recipient_id')),
                    default=F('sender_id'),
                    output_field=IntegerField()
                )
            )
            .values('user1', 'user2')
            .annotate(last=Max('date'))
            .order_by('-last')
        )

        for convo in latest_messages:
            other_user_id = convo['user1'] if convo['user1'] != for_user.id else convo['user2']
            other_user = User.objects.get(pk=other_user_id)

            last_message = Message.objects.filter(
                Q(sender=for_user, recipient=other_user) |
                Q(sender=other_user, recipient=for_user)
            ).order_by('-date').first()

            unread_count = Message.objects.filter(
                sender=other_user, recipient=for_user, is_read=False
            ).count()

            # Verifica se o último mensagem foi enviado por for_user
            sent_by_user = last_message.sender == for_user if last_message else False

            # Se for_user enviou o último mensagem, verifica se o destinatário leu
            is_read_by_recipient = None
            if sent_by_user and last_message:
                recipient_copy = Message.objects.filter(
                    user=last_message.recipient,
                    sender=last_message.sender,
                    recipient=last_message.recipient,
                    date=last_message.date
                ).first()
                is_read_by_recipient = recipient_copy.is_read if recipient_copy else False

            conversation_list.append({
                'user': other_user,
                'last': convo['last'],
                'unread': unread_count,
                'body': last_message.body if last_message else '',
                'sent_by_user': sent_by_user,
                'is_read_by_recipient': is_read_by_recipient
            })

        return conversation_list