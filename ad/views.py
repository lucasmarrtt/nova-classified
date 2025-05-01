import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Ad
import logging
from requests.exceptions import RequestException
import re
import time
from home . models import UserAd
from django.db.models import Q







def ad_detail(request, slug):
    try:
        detail = Ad.objects.get(slug=slug)
    except Ad.DoesNotExist:
        return render(request, 'not-found.html', {'message': "This page has been deleted."}, status=404)
    
    context = {
        'ad_detail': detail
    }
    return render(request, 'ad-detail.html', context)


def ad_list(request):
    # Obtendo o termo de busca, se existir
    search_term = request.GET.get('search', '').strip()

    # Aplicando a busca no título, sem se preocupar com maiúsculas/minúsculas e acentos
    ad = Ad.objects.all()

    if search_term:
        # Normaliza o termo de pesquisa para minúsculas e sem acentos
        ad = ad.filter(Q(ad_title__icontains=search_term))

    paginator = Paginator(ad, 14)

    page_number = request.GET.get("page")
    ad_list = paginator.get_page(page_number)

    context = {
        'ad_list': ad_list,
        'search_term': search_term  # Passando o termo de busca para manter no input
    }
    return render(request, 'ad-list.html', context)