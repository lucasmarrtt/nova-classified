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



BASE_CRAIGSLIST_URL = 'https://newyork.craigslist.org/search/bbb?query={}#search=1~thumb~0~100'

def ad_home(request):
    ad = Ad.objects.all().order_by('?')
    user_ad = UserAd.objects.all().order_by('?')

    ad_details = []

    if request.method == 'POST':
        search = request.POST.get('search')
        location = request.POST.get('location')
        final_url = BASE_CRAIGSLIST_URL.format(quote_plus(search))

        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.5615.49 Safari/537.36',
            'Referer': 'https://www.example.com/',  # Atualizei o referer para um exemplo genérico
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',  # Incluído 'image/avif' para maior variedade
            'Accept-Language': 'en-US,en;q=0.8,pt-BR;q=0.6',  # Adicionado 'pt-BR' para simular um usuário de língua portuguesa
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Cache-Control': 'max-age=0',  # Adicionado para simular navegação normal
            'Upgrade-Insecure-Requests': '1'  # Comum em tráfego de navegadores modernos
        }


        
        response = requests.get(final_url, headers=headers)
        data = response.text
        soup = BeautifulSoup(data, 'html.parser')

        # Exibe blocos HTML 
        #print(data)
    

        ad_blocks = soup.find_all('li', class_='cl-static-search-result')
            
        for block in ad_blocks:
            title_element = block.find('div', class_='title')
            price_element = block.find('div', class_='price')
            location_element = block.find('div', class_='location')
            url_element = block.find('a').get('href')

            # ==== === #
            
            title = title_element.text if title_element else 'N/A'
            price = price_element.text if price_element else 'N/A'
            location = location_element.text if location_element else 'N/A'
            url = url_element if url_element else 'N/A'


            # Verifica se o url_element não é 'N/A'
            if url_element != 'N/A':
                try:
                    # Envia uma solicitação HTTP para a URL
                    response = requests.get(url_element, headers=headers)
                    page_content = response.text

                    # Use BeautifulSoup para analisar o conteúdo da página
                    soup_page = BeautifulSoup(page_content, 'html.parser')

                    # Encontre a div com as classes "swipe" e "swipe-wrap"
                    swipe_div = soup_page.find('div', class_='swipe-wrap')

                    # Obtenha a tag img dentro da div
                    img_element = swipe_div.find('img') if swipe_div else None
                    img_src = img_element['src'] if img_element and 'src' in img_element.attrs else 'N/A'

                    # Encontre a tag section com id 'postingbody'
                    postingbody_section = soup_page.find('section', id='postingbody')

                    # Remove a div interna se existir
                    if postingbody_section:
                        inner_div = postingbody_section.find('div', class_='print-information print-qrcode-container')
                        if inner_div:
                            inner_div.decompose()  # Remove a div interna

                        # Obtenha o texto do section sem a div interna
                        postingbody_text = postingbody_section.get_text(separator="\n", strip=True)
                        print(f"Content of postingbody: {postingbody_text}")

                    print(f"Title of the page: {img_src}")


                except Exception as e:
                    print(f"Error accessing URL {url_element}: {e}")


            # Limpando e formatando o título
            cleaned_title = re.sub(r'[^a-zA-Z0-9\s]', '', title).lower().title()

            # Limpando e formatando o preço
            cleaned_price = re.sub(r'[^a-zA-Z0-9\s]', '', price).lower().title()

            # Limpando e formatando a localização
            cleaned_location = re.sub(r'[^a-zA-Z0-9\s]', '', location).lower().title()

            # Adiciona à base de dados com os textos limpos
            Ad.objects.get_or_create(ad_title=cleaned_title, img_src=img_src, price=cleaned_price, location=cleaned_location, url=url, content=postingbody_text)

            

            ad_details.append({
                'title': title,
                'price': price,
                'location': location,
                'url': url,
                'img_src': img_src,
            })

    # Paginator Block
    paginator = Paginator(ad, 10)   
    page_number = request.GET.get("page")
    ad = paginator.get_page(page_number)

    context = {
        'ad_list': ad,
        'user_ad_list': user_ad,
        #'post_titles': post_titles,  # Passa os títulos dos anúncios para o contexto
        'ad_details': ad_details
    }
    return render(request, 'index.html', context)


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