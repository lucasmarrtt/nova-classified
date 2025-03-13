from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
from stdimage.models import StdImageField
import random
import shortuuid
from django.utils.text import slugify


def generate_unique_numeric_identifier(length=8):
    while True:
        identifier = ''.join(random.choices('0123456789', k=length))
        if not UserAd.objects.filter(unique_object_identifier=identifier).exists():
            return identifier


class UserAd(models.Model):
    unique_object_identifier = models.CharField(max_length=15, default=generate_unique_numeric_identifier, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image_01 = StdImageField(
        'Image', 
        upload_to='ad',
        variations={'thumb': {'width': 500, 'height': 300, 'crop': True}},
        null=True, blank=True
    )
    image_02 = StdImageField(
        'Image', 
        upload_to='ad',
        variations={'thumb': {'width': 500, 'height': 300, 'crop': True}},
        null=True, blank=True
    )
    image_03 = StdImageField(
        'Image', 
        upload_to='ad',
        variations={'thumb': {'width': 500, 'height': 300, 'crop': True}},
        null=True, blank=True  
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, null=True, blank=True)
    CATEGORY_CHOICES = [
        ('cleaning', 'Cleaning Services'),
        ('construction', 'Construction Services'),
        ('delivery', 'Delivery Services'),
        ('landscaping', 'Landscaping & Gardening'),
        ('moving', 'Moving & Storage'),
        ('it_support', 'IT Support & Services'),
        ('personal_training', 'Personal Training'),
        ('photography', 'Photography & Videography'),
        ('plumbing', 'Plumbing Services'),
        ('electrical', 'Electrical Services'),
        ('painting', 'Painting Services'),
        ('tutoring', 'Tutoring & Education'),
        ('automotive', 'Automotive Services'),
        ('beauty', 'Beauty & Wellness'),
        ('legal', 'Legal Services'),
        ('accounting', 'Accounting & Financial Services'),
        ('pet_care', 'Pet Care Services'),
        ('repair', 'Appliance Repair'),
        ('marketing', 'Marketing & Advertising'),
        ('writing', 'Writing & Translation'),
        ('consulting', 'Consulting Services'),
        ('event_planning', 'Event Planning & Catering'),
        ('healthcare', 'Healthcare Services'),
        ('jobs', 'Jobs'),
        ('other', 'Other Services'),
    ]
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    zipcode = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(editable=True)
    
    '''
    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(days=30)
        super().save(*args, **kwargs)

    def save(self, *args, **kwargs):
        value = f'{self.title}, {self.unique_object_identifier}' 
        self.slug = slugify(value, allow_unicode=False)
        super().save(*args, **kwargs)     
    '''

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(days=30)

        value = f'{self.title}, {self.unique_object_identifier}' 
        self.slug = slugify(value, allow_unicode=False)
        
        super().save(*args, **kwargs)
    
        
   
    
class Coin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f'{self.user.username} - {self.quantity} Coins'

    @classmethod
    def create_coin_for_user(cls, sender, instance, created, **kwargs):
        if created:
            cls.objects.create(user=instance, quantity=0)

post_save.connect(Coin.create_coin_for_user, sender=User)
        