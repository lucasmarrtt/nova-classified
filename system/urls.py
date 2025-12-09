"""sistema URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

from django.urls import re_path as url

from django.conf.urls.static import static
from django.conf import settings 

from django.views.static import serve
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static


# Sitemap
from home.sitemap import AdSitemap
from django.contrib.sitemaps.views import sitemap

sitemaps = {
    'profiles': AdSitemap
}


urlpatterns = [
    path('admin@lucas/', admin.site.urls),
    path('', include('ad.urls')),
    path('', include('home.urls')),
    path('', include('profiles.urls')),
    path('', include('direct.urls')),
    path('', include('reset_password.urls')),

    # Sitemap
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
    path("sitemap.xml/", sitemap, {"sitemaps": sitemaps}),

    # Well Known folder
    path('.well-known/<path:path>', serve, {'document_root': f"{settings.BASE_DIR}/.well-known"}),

    # Sign in with Google
    path('accounts/', include('allauth.urls')),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


# Redirecionamento permanente para a URL sem a barra final
urlpatterns += [
    path("sitemap.xml/", lambda request: HttpResponseRedirect("/sitemap.xml"), name="sitemap_redirect"),
]

urlpatterns += staticfiles_urlpatterns()

admin.AdminSite.site_header = 'Sistema de gerenciamento Nexxt'
admin.AdminSite.site_title = 'Painel Nexxt'
admin.AdminSite.index_title = 'Sistema de gerenciamento Nexxt'


handler404 = 'home.views.page_not_found'

