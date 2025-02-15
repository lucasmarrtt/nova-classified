from django import forms 
from . models import Profile


# Forms 

class ProfileModelForm(forms.ModelForm):
	class Meta:
		model = Profile 
		fields = ( 'phone', 'full_name', 'avatar', )
		



		