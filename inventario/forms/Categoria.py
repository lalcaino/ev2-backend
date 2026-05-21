from django import forms
from inventario.models import Categoria

class CategoriaForm(forms.ModelForm):
	class Meta:
		model = Categoria
		fields = '__all__'
 