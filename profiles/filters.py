import django_filters
from django.db.models import Q

from . models import Profile


# Filters
'''
class ProfileFilter(django_filters.FilterSet):
    # Aqui filtramos o campo Company Name com a correspondencia exata
    ad_title = django_filters.CharFilter(
        field_name='ad_title', label='Mot clé :', lookup_expr='icontains',

    )
    
    # Aqui filtramos o campo categoria
    class Meta:
        model = Profile
        
        fields = ['state', 'city', 'category' ]


# Global Filter 
class ProfileFilter(django_filters.FilterSet):
    q = django_filters.CharFilter(
        method='search',
        label='Recherche globale'
    )

    def search(self, queryset, name, value):
        if value:
            words = value.split()
            query = Q()
            for word in words:
                query |= (
                    Q(ad_title__icontains=word) |
                    Q(state__icontains=word) |
                    Q(city__icontains=word) |
                    Q(category__icontains=word) |
                    Q(state__icontains=word) 
                )
            return queryset.filter(query)
        else:
            return queryset

    class Meta:
        model = Profile
        fields = ['state', 'city', 'category']

'''