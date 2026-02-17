from django import forms
from .models import Perfil, Projecto

class PerfilForm(forms.ModelForm):
    class ImageField(forms.ImageField): # Para que el input de imagen se vea bien
        widget = forms.FileInput

    class Meta:
        model = Perfil
        fields = ['nombre', 'telefono', 'email', 'foto', 'bio']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none'}),
            'telefono': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none'}),
            'email': forms.EmailInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none'}),
            'foto': forms.FileInput(attrs={'class': 'w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100'}),
            'bio': forms.Textarea(attrs={
                'class': 'w-full p-3 rounded-lg border border-slate-300 h-32 focus:ring-2 focus:ring-blue-500 outline-none',
                'placeholder': 'Escribe aquí tu biografía profesional...'
            }),
        }

class ProjectoForm(forms.ModelForm):
    class Meta:
        model = Projecto
        fields = ['titulo', 'descripcion', 'imagen', 'url']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none'}),
            'descripcion': forms.Textarea(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none', 'rows': 3}),
            'url': forms.URLInput(attrs={'class': 'w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500 outline-none'}),
            'imagen': forms.FileInput(attrs={'class': 'w-full text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100'}),
        }