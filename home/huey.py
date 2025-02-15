from huey.contrib.djhuey import HUEY

@HUEY.periodic_task(crontab(hour='0', minute='0'))
def delete_expired_ads():
    from django.utils import timezone
    from home.models import UserAd  # Import dentro da função para evitar erro de import circular

    now = timezone.now()
    expired_ads = UserAd.objects.filter(expires_at__lte=now)
    count = expired_ads.count()
    expired_ads.delete()
    print(f"{count} anúncios expirados foram deletados.")
