from django.contrib import admin
from .models import UserAd

class UserAdAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'title', 'category', 'is_paid', 'created_at', 'expires_at')
    search_fields = ('user__username', 'title', 'category')
    list_filter = ('is_paid', 'category', 'created_at', 'expires_at')
    readonly_fields = ('created_at', 'expires_at')  # Caso queira evitar edição manual
    ordering = ('-created_at',)  # Ordenar por data de criação


admin.site.register(UserAd, UserAdAdmin)





