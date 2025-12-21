
from django.db import models
from django.contrib.auth.models import User, AbstractUser, UserManager
from django.core.files.base import ContentFile
from . utils import get_random_code, create_new_ref_number
from PIL import Image
import io

from PIL import Image
import io


# STD image
from stdimage.models import StdImageField
from stdimage.validators import MaxSizeValidator

# Slug url 
from django.utils.text import slugify
from django.urls import reverse 

# Sitemap
from django.urls import reverse

# Create your models here.


def resize_image(image_field, max_width=200, max_height=200, quality=85):
    with Image.open(image_field) as img:
        if img.width > max_width or img.height > max_height:
            output_size = (max_width, max_height)
            img.thumbnail(output_size, Image.Resampling.LANCZOS)

        output = io.BytesIO()
        img.save(output, format=img.format, quality=quality, optimize=True)
        output.seek(0)  # importante: volta pro início do BytesIO
        # atribuindo como ContentFile
        image_field.save(image_field.name, ContentFile(output.read()), save=False)

class Profile(models.Model):  
	updated = models.DateTimeField(auto_now=True)
	created = models.DateTimeField(auto_now_add=True)
	user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
	avatar = StdImageField(upload_to='avatars', null=True, blank=True) 
	name = models.CharField(max_length=255, null=True, blank=True)
	

	#class Meta:
		#ordering = ('-created', )

	def __str__(self):
		return f'{self.user.username}, {self.created}'

	'''
	def save(self, *args, **kwargs):
		value = f'{self.user.username}, {self.ad_title}'
		self.slug = slugify(value, allow_unicode=False)
		super().save(*args, **kwargs)	
	'''	

	'''
	def save(self, *args, **kwargs):
		ex = False
		if self.first_name and self.last_name:
			to_slug = slugify(str(self.first_name) + ' ' + str(self.last_name))
			ex = Profile.objects.filter(slug=to_slug).exists()
			while ex:
				company = self.company_name
				
				#to_slug = slugify(to_slug + ' ' + str(get_random_code()))
				to_slug = slugify(to_slug + ' ' + company)
				ex = Profile.objects.filter(slug=to_slug).exists()
		else:
			to_slug = str(self.user)
		self.slug = to_slug	
		super().save(*args, **kwargs)'''	

	class Meta:
		verbose_name = 'Profile'
		verbose_name_plural = 'Profile'	


	def save(self, *args, **kwargs):
	    if self.avatar:
	        resize_image(self.avatar)

	    super().save(*args, **kwargs)	

	# Sitemap
	'''
	def get_absolute_url(self):
	    return reverse('profile-detail', args=[str(self.slug)])	
	'''

	