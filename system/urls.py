from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from django.contrib.sitemaps.views import sitemap
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponseRedirect

# Sitemap
from home.sitemap import AdSitemap

# Configuração de sitemaps
sitemaps = {
    'profiles': AdSitemap,
}

# URLs principais
urlpatterns = [
    # Admin
    path('admin@lucas/', admin.site.urls),

    # Apps
    path('', include('ad.urls')),
    path('', include('home.urls')),
    path('', include('profiles.urls')),
    path('', include('reset_password.urls')),

    # Sitemap
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    
    # Well-Known (para validações SSL, ACME, etc)
    path('.well-known/<path:path>', serve, {'document_root': f"{settings.BASE_DIR}/.well-known"}),

    # Login social
    path('accounts/', include('allauth.urls')),
]

# Redirecionamento permanente para sitemap sem barra final
urlpatterns += [
    path("sitemap.xml/", lambda request: HttpResponseRedirect("/sitemap.xml"), name="sitemap_redirect"),
]

# Servir arquivos de mídia e estáticos
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
urlpatterns += staticfiles_urlpatterns()

# Customização do admin
admin.AdminSite.site_header = 'Sistema de gerenciamento Nexxt'
admin.AdminSite.site_title = 'Painel Nexxt'
admin.AdminSite.index_title = 'Sistema de gerenciamento Nexxt'

# Handler 404 customizado
handler404 = 'home.views.page_not_found'
