from django.contrib.sitemaps import Sitemap
from ad . models import Ad 


class AdSitemap(Sitemap):
	changefreq = 'weekly'
	priority = 0.9
	def items(self):
		return Ad.objects.all()
	def lastmod(self, obj):
	    return obj.updated	
