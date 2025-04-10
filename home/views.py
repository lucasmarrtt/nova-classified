import os
import time
import json
import stripe
import redis
import logging
from datetime import timedelta
from base64 import urlsafe_b64decode

from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404, HttpResponse, HttpResponseRedirect, JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.template import loader
from django.views.generic import View
from django.urls import reverse_lazy
from django.utils import timezone
from django.db.models.query_utils import Q
from django.db.models.functions import Random
from django.db.models import Count
from django.core.paginator import Paginator
from django.core.mail import send_mail, BadHeaderError
from django.template.loader import render_to_string
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

from django.contrib.auth import (
    authenticate, login, logout, update_session_auth_hash
)
from django.contrib.auth.decorators import (
    login_required, user_passes_test
)
from django.contrib.auth.models import User
from django.contrib.auth.forms import (
    UserCreationForm, PasswordResetForm, PasswordChangeForm
)
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from profiles.models import Profile
from profiles.forms import ProfileModelForm
from .models import UserAd, Coin
from .forms import FreeUserAdForm, UserAdForm, RegisterUserForm

logger = logging.getLogger(__name__)

# Send archives for ad
import os
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

stripe.api_key = settings.STRIPE_SECRET_KEY

# Create your views here.

def page_not_found(request, exception):
	return render(request, 'not-found.html')

# View not used
def index(request):

    if request.user.is_authenticated:
        review_count = Review.objects.filter(profile__user=request.user).count()
    else:
        review_count = 0

    profiles = Profile.objects.filter(advertiser=True, is_premium=True).order_by('?')
    filtered_profiles = ProfileFilter(request.GET, queryset=profiles).qs

    paginator = Paginator(filtered_profiles, 11)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'review_count': review_count,
        'filter': ProfileFilter(request.GET, queryset=profiles),
        'person_page_obj': page_obj,
    }

    return render(request, 'new/index.html', context)


'''
def index(request):
	context = {}

	if request.user.is_authenticated:
		review = Review.objects.filter(user=request.user).count()	
		context['review_count'] = review
	
	filter = ProfileFilter(
		request.GET, 
		queryset = Profile.objects.filter(advertiser=True)
	)

	def get_template_names(self):
		if self.request.htmx:
			print("xxxx")
		return "index.html"	

	context['filter'] = filter
	paginated_filtered_persons = Paginator(filter.qs, 12)
	page_number = request.GET.get('page')
	person_page_obj = paginated_filtered_persons.get_page(page_number)
	context['person_page_obj'] = person_page_obj
	return render(request, 'index.html', context)
'''



def pricing(request):
    return render(request, 'buy-coins.html')


def sign_up(request):
	if request.user.is_authenticated:
		return redirect('/')
	else:	
	    if request.method == 'POST':
	        username = request.POST.get('username')
	        email = request.POST.get('email')
	        password1 = request.POST.get('password1')
	        password2 = request.POST.get('password2')
	        
	        user_data = {
	            'username': username,
	            'email': email,
	            'password1': password1,
	            'password2': password2,
	        }

	        form = RegisterUserForm(user_data)
	        
	        if form.is_valid():
	            form.save()
	            return JsonResponse({'message': 'Your account has been created'}, status=200)
	        else:
	            errors = {field: [{'message': error['message'], 'code': error['code']} for error in errors] for field, errors in form.errors.get_json_data().items()}
	            return JsonResponse({'errors': errors}, status=400)
	    else:
	        return redirect('/')


def sign_in(request):
	if request.user.is_authenticated:
		return redirect('/')
	else:	
	    if request.method == 'POST':
	        username = request.POST.get('username')
	        password = request.POST.get('password')
	        user = authenticate(request, username=username, password=password)
	        if user is not None:
	            login(request, user)
	            return JsonResponse({'success': True, 'redirect_url': '/profile'})
	        else:
	            return JsonResponse({'success': False, 'message': 'Your login details are incorrect'})
	    #return JsonResponse({'success': False, 'message': 'Invalid request method'}, status=400)
	    return redirect('/')


def sign_out(request):
	logout(request)
	return redirect('/')


@login_required
def profile(request):
    ad = UserAd.objects.filter(user=request.user).count()
    coin = Coin.objects.get(user=request.user)
    quantity = coin.quantity 

    context = {'ad': ad, 'coin': quantity}
    return render(request, 'profile.html', context)



def ad_detail_2(request, slug):
    ad = UserAd.objects.get(slug=slug)

    context = {'ad_detail': ad}
    return render(request, 'ad-detail-2.html', context)    



'''
@login_required
def add_new_ad(request):
    user = request.user
    coins = Coin.objects.filter(user=user).first()

    if not coins:
        coins = Coin(user=user, quantity=0)  # Criar o modelo de Coin se não existir
        coins.save()

    # Verificar se o usuário já possui um anúncio gratuito
    has_free_ad = UserAd.objects.filter(user=user, is_paid=False).exists()

    if not has_free_ad:
        # Permitir criar um anúncio gratuito
        if request.method == "POST":
            title = request.POST['title']
            category = request.POST['category']
            description = request.POST['description']
            image_01 = request.FILES.get('image_01')  
            image_02 = request.FILES.get('image_02')
            image_03 = request.FILES.get('image_03')
            zipcode = request.POST['zipcode']
            state = request.POST['state']
            city = request.POST['city']
            phone = request.POST['phone']
            
            ad = UserAd(
                user=user, title=title, category=category, description=description, 
                image_01=image_01, image_02=image_02, image_03=image_03,
                zipcode=zipcode, state=state, city=city, phone=phone, is_paid=False
            )
            ad.save()
            return redirect('/profile')
        
        return render(request, 'add-new-ad.html')

    # Caso já tenha usado o anúncio gratuito, verificar se ele tem coins suficientes
    if coins.quantity > 0:
        # Deduzir 1 coin para criar um anúncio pago
        if request.method == "POST":
            title = request.POST['title']
            category = request.POST['category']
            description = request.POST['description']
            image_01 = request.FILES.get('image_01')  
            image_02 = request.FILES.get('image_02')
            image_03 = request.FILES.get('image_03')
            zipcode = request.POST['zipcode']
            state = request.POST['state']
            city = request.POST['city']
            phone = request.POST['phone']
            
            ad = UserAd(
                user=user, title=title, category=category, description=description, 
                image_01=image_01, image_02=image_02, image_03=image_03,
                zipcode=zipcode, state=state, city=city, phone=phone, is_paid=True
            )
            ad.save()

            # Deduzir uma coin
            coins.quantity -= 1
            coins.save()
            return redirect('/profile')
    
    # Se o usuário não tem coins e já usou o anúncio gratuito, mostrar mensagem de erro
    return render(request, 'add-new-ad.html', {"error": "Você não possui créditos suficientes para criar um novo anúncio."})
'''


@login_required
def add_new_ad(request):
    user = request.user
    coins = Coin.objects.filter(user=user).first()
    
    if not coins:
        coins = Coin(user=user, quantity=0)
        coins.save()
    
    # Verificar se o usuário já possui um anúncio gratuito ativo
    has_free_ad = UserAd.objects.filter(user=user, is_paid=False).exists()
    
    error_message = None
    if has_free_ad and coins.quantity == 0:
        error_message = "You already have a free ad active, buy coins to continue publishing."
    
    if request.method == "POST" and not error_message:
        title = request.POST['title']
        category = request.POST['category']
        description = request.POST['description']
        image_01 = request.FILES.get('image_01')  
        image_02 = request.FILES.get('image_02')
        image_03 = request.FILES.get('image_03')
        zipcode = request.POST['zipcode']
        state = request.POST['state']
        city = request.POST['city']
        phone = request.POST['phone']
        
        # Se não houver um anúncio gratuito, criar um gratuito
        if not has_free_ad:
            is_paid = False
        else:
            # Se já tiver um gratuito, só pode criar pago se tiver coins
            if coins.quantity > 0:
                is_paid = True
                coins.quantity -= 1
                coins.save()
            else:
                error_message = "Você não possui créditos suficientes para criar um novo anúncio."
                return render(request, 'add-new-ad.html', {"error": error_message})
        
        ad = UserAd(
            user=user, title=title, category=category, description=description, 
            image_01=image_01, image_02=image_02, image_03=image_03,
            zipcode=zipcode, state=state, city=city, phone=phone, is_paid=is_paid
        )
        ad.save()
        
        return redirect('/profile')
    
    return render(request, 'add-new-ad.html', {"error": error_message})



@login_required
def update_ad(request, ad_id):
    ad = get_object_or_404(UserAd, id=ad_id, user=request.user)  # garante que o anúncio pertence ao usuário

    if request.method == 'POST':
        form = UserAdForm(request.POST, request.FILES, instance=ad)
        if form.is_valid():
            updated_ad = form.save(commit=False)
            updated_ad.user = request.user  # geralmente desnecessário aqui, mas é seguro
            updated_ad.save()
            return redirect('/ad-created')  # redirecione para onde quiser
    else:
        form = UserAdForm(instance=ad)

    return render(request, 'update-ad.html', {'form': form})




@login_required
def buy_coins(request):
    if request.method == "POST":
        quantity_option = request.POST.get('quantity_option')

        if quantity_option == '1_coin':
            quantity = 1
            total_amount = 150  # Preço de 1 coin (em centavos)
        elif quantity_option == '10_coins':
            quantity = 10
            total_amount = 1000  # Preço de 10 coins (em centavos)
        else:
            return redirect('buy_coins')  # Se a opção não for válida, redireciona de volta

        # Criar uma sessão de pagamento no Stripe
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': f'{quantity} Coin(s) Purchase',
                    },
                    'unit_amount': total_amount,
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri('/payment-success/') + f'?quantity={quantity}',
            cancel_url=request.build_absolute_uri('/payment-cancel/'),
            client_reference_id=request.user.id  # Associar o pagamento ao usuário
        )

        return redirect(session.url, code=303)

    return render(request, 'buy-coins.html')



@login_required
def payment_success(request):
    return render(request, 'payment-success.html')



@login_required
def payment_cancel(request):
    return render(request, 'payment_cancel.html')


@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    endpoint_secret = settings.STRIPE_WEBHOOK_SECRET

    event = None

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except ValueError as e:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        return HttpResponse(status=400)

    # Processar o evento do Stripe
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        user_id = session['client_reference_id']
        total_amount = session['amount_total']

        # Determinar a quantidade de coins com base no total_amount
        if total_amount == 150:
            quantity = 1
        elif total_amount == 1000:
            quantity = 10
        else:
            # Caso tenha um valor inesperado
            return HttpResponse(status=400)

        user = User.objects.get(id=user_id)
        coin, created = Coin.objects.get_or_create(user=user)
        
        # Atualiza a quantidade de coins
        coin.quantity += quantity
        coin.save()

    return HttpResponse(status=200)






########################################
# Strip Configuration Start #
########################################


'''
def add_new_ad(request):
    if request.method == 'POST':
        user = request.user
        form = UserAdForm(request.POST, request.FILES)

        existing_free_ad = UserAd.objects.filter(user=user, is_paid=False).exists()

        if existing_free_ad:
            try:
                if form.is_valid():
                    ad_data = {
                        'title': form.cleaned_data.get('title', ''),
                        'category': form.cleaned_data.get('category', ''),
                        'description': form.cleaned_data.get('description', ''),
                        'zipcode': form.cleaned_data.get('zipcode', ''),
                        'city': form.cleaned_data.get('city', ''),
                        'state': form.cleaned_data.get('state', ''),
                        'phone': form.cleaned_data.get('phone', ''),
                        'user_id': user.id
                    }

                    # Salvar as imagens temporariamente
                    for img_field in ['image_01', 'image_02', 'image_03']:
                        if img_field in request.FILES:
                            file = request.FILES[img_field]
                            temp_path = default_storage.save(f'temp/{file.name}', ContentFile(file.read()))
                            ad_data[img_field] = temp_path

                    request.session['ad_data'] = ad_data

                    checkout_session = stripe.checkout.Session.create(
                        payment_method_types=['card'],
                        line_items=[{
                            'price_data': {
                                'currency': 'usd',
                                'product_data': {
                                    'name': 'User Ad',
                                },
                                'unit_amount': 99,
                            },
                            'quantity': 1,
                        }],
                        mode='payment',
                        success_url=request.build_absolute_uri('/ads/success/'),
                        cancel_url=request.build_absolute_uri('/ads/cancel/'),
                    )

                    return HttpResponseRedirect(checkout_session.url)

                else:
                    return JsonResponse({'error': 'Dados inválidos'}, status=400)

            except Exception as e:
                return JsonResponse({'error': str(e)}, status=500)

        else:
            if form.is_valid():
                ad = form.save(commit=False)
                ad.user = user
                ad.is_paid = False
                ad.save()

                return HttpResponseRedirect('/profile')
            else:
                return JsonResponse({'error': 'Dados inválidos'}, status=400)

    else:
        form = UserAdForm()

    return render(request, 'add-new-ad.html', {'form': form})





@csrf_exempt
def stripe_webhook(request):
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    endpoint_secret = settings.STRIPE_WEBHOOK_SECRET
    event = None

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except ValueError as e:
        logger.error("Payload inválido recebido no webhook.")
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError as e:
        logger.error("Assinatura inválida no webhook.")
        return JsonResponse({'error': 'Invalid signature'}, status=400)

    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        try:
            ad_data = session.get('metadata', {})
            user_id = ad_data.get('user_id')
            user = User.objects.get(id=user_id)

            ad = UserAd(
                user=user,
                title=ad_data.get('title'),
                category=ad_data.get('category'),
                description=ad_data.get('description'),
                zipcode=ad_data.get('zipcode'),
                city=ad_data.get('city'),
                state=ad_data.get('state'),
                phone=ad_data.get('phone'),
                is_paid=True
            )

            # Carregar as imagens salvas temporariamente
            for img_field in ['image_01', 'image_02', 'image_03']:
                temp_path = ad_data.get(img_field)
                if temp_path:
                    with default_storage.open(temp_path, 'rb') as f:
                        file_content = ContentFile(f.read())
                        setattr(ad, img_field, file_content)

            ad.save()

            # Remover arquivos temporários
            for temp_path in ad_data.values():
                if temp_path and default_storage.exists(temp_path):
                    default_storage.delete(temp_path)

        except Exception as e:
            logger.error(f"Erro ao processar evento de webhook: {str(e)}")
            return JsonResponse({'error': 'Erro ao processar o evento de pagamento.'}, status=500)

    return JsonResponse({'status': 'success'})




def checkout_success(request):
    ad_data = request.session.pop('ad_data', None)

    if ad_data:
        user = request.user
        ad = UserAd(
            user=user,
            title=ad_data['title'],
            category=ad_data['category'],
            description=ad_data['description'],
            zipcode=ad_data['zipcode'],
            city=ad_data['city'],
            state=ad_data['state'],
            phone=ad_data['phone'],
            image_01=ad_data['image_01'],  # URL das imagens
            image_02=ad_data['image_02'],
            image_03=ad_data['image_03'],
            is_paid=True
        )
        ad.save()
        return render(request, 'checkout-success.html', {'ad': ad})

    return JsonResponse({'error': 'Dados do anúncio não encontrados na sessão.'}, status=400)

def checkout_cancel(request):
    return render(request, 'checkout_cancel.html', {
        'message': 'Pagamento cancelado. Tente novamente.'
    })
'''

####################
# Strip Configuration End #
####################


@login_required
def ad_created(request):

    ad_list = UserAd.objects.filter(user=request.user).order_by('-created_at')

    context = {
        'ad_list': ad_list
    }

    return render(request, 'ad-created.html', context) 


def support(request):
    return render(request, 'support.html')



@login_required
def settings(request):
    user = request.user
    profile = user.profile  # Assumindo que existe o OneToOne para Profile

    profile_form = ProfileModelForm(instance=profile)
    password_form = PasswordChangeForm(user=user)

    if request.method == 'POST':
        if 'update_profile' in request.POST:
            profile_form = ProfileModelForm(request.POST, request.FILES, instance=profile)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Perfil atualizado com sucesso.')
                return redirect('/settings')

        elif 'change_password' in request.POST:
            password_form = PasswordChangeForm(user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Senha alterada com sucesso.')
                return redirect('/settings')

        elif 'delete_account' in request.POST:
            user.delete()
            messages.warning(request, 'Conta excluída com sucesso.')
            logout(request)
            return redirect('/')

    return render(request, 'settings.html', {
        'profile_form': profile_form,
        'password_form': password_form
    })


def privacy_policy(request):
	return render(request, 'privacy-policy.html')




# Coin promotion modal 

def coin_promotion_modal(request):
    if request.user.is_authenticated:
        return redirect('/profile')  # Usuário já logado? Vai direto pro perfil

    if request.method == 'POST':
        form = RegisterUserForm(request.POST)

        if form.is_valid():
            user = form.save()

            # Cria ou recupera Coin (evita IntegrityError)
            coin, created = Coin.objects.get_or_create(user=user)
            coin.quantity += 5
            coin.save()

            # Login automático
            authenticated_user = authenticate(
                username=user.username,
                password=request.POST['password1']
            )
            if authenticated_user:
                login(request, authenticated_user)
                return redirect('/coin-promotion-modal-success')

        # Se o form não for válido, renderiza com erros
        return render(request, 'coin-promotion-modal.html', {'form': form})

    else:
        # GET: renderiza o formulário
        form = RegisterUserForm()
        return render(request, 'coin-promotion-modal.html', {'form': form})


@login_required
def coin_promotion_modal_success(request):
    return render(request, 'coin-promotion-modal-success.html')
