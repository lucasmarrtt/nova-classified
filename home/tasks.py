from celery import shared_task
from django.utils import timezone
from home.models import UserAd

@shared_task
def delete_expired_ads():
    # Pega a data e hora atual
    now = timezone.now()
    
    # Busca os anúncios que já expiraram
    expired_ads = UserAd.objects.filter(expires_at__lte=now)
    
    # Verifica quantos anúncios foram encontrados
    count = expired_ads.count()
    
    # Exclui os anúncios expirados
    expired_ads.delete()

    # Retorna a quantidade de anúncios excluídos para depuração
    return f"{count} anúncios expirados foram deletados."
