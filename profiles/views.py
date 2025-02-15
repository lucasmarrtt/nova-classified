from django.shortcuts import render
from  . models import Profile
from . forms import ProfileModelForm

# Create your views here.

def profile_edit(request):
	profile = Profile.objects.get(user=request.user)
	form = ProfileModelForm(request.POST or None, request.FILES or None, instance=profile)
	confirm = False

	if request.method == 'POST':
		if form.is_valid():
			form.save()
			confirm = True
	# Ver se funciona se não deleta	
	form = ProfileModelForm(instance=profile)

	context = {
	    'profile': profile,
	    'form': form, 
	    'confirm': confirm
	}

	return render(request, 'new/edit-profile.html', context)