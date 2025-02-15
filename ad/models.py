from django.db import models
from django.urls import reverse 
from django.utils.text import slugify
import random
import shortuuid

# Create your models here.

def generate_unique_numeric_identifier(length=8):
    while True:
        identifier = ''.join(random.choices('0123456789', k=length))
        if not Ad.objects.filter(unique_object_identifier=identifier).exists():
            return identifier

class Ad(models.Model):
    unique_object_identifier = models.CharField(max_length=8, default=generate_unique_numeric_identifier, editable=False, unique=True)
    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated = models.DateTimeField(auto_now=True, null=True, blank=True)
    ad_title = models.CharField(max_length=255, null=True, blank=True)
    slug = models.SlugField(max_length=255, unique=True, null=True, blank=True)
    img_src = models.CharField(max_length=255, null=True, blank=True)
    price = models.CharField(max_length=255, null=True, blank=True)
    url = models.CharField(max_length=255, null=True, blank=True)
    location = models.CharField(max_length=255, null=True, blank=True)
    content = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.ad_title

    class Meta:
        verbose_name = 'Ad'
        verbose_name_plural = 'Ad'    

    def get_absolute_url(self):
	    return reverse('ad-detail', args=[str(self.slug)])    

    def save(self, *args, **kwargs):
        value = f'{self.ad_title}, {self.unique_object_identifier}' 
        self.slug = slugify(value, allow_unicode=False)
        super().save(*args, **kwargs)