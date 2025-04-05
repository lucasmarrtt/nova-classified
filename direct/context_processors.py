from .models import Message

def unread_message_counter(request):
    if request.user.is_authenticated:
        count = Message.objects.filter(user=request.user, is_read=False).count()
        return {'unread_message_count': count}
    return {}
