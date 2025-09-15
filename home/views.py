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
from ad . models import Ad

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

    ad = Ad.objects.all().order_by('-created')
    user_ad = UserAd.objects.all().order_by('?')

    # Paginator Block
    paginator = Paginator(ad, 10)   
    page_number = request.GET.get("page")
    ad = paginator.get_page(page_number)

    context = {
        'ad_list': ad,
        'user_ad_list': user_ad,
    }

    return render(request, 'index.html', context)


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

def login_in(request):
    return render(request, 'sign-in.html')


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
