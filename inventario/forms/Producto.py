from django import forms as django_forms
from inventario.models import Producto

class ProductoForm(django_forms.ModelForm):
	class Meta:
		model = Producto
		fields = '__all__'