from django import forms
from .models import Post
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'No que você está pensando hoje?',
                'style': 'width: 100%; border-radius: 8px; padding: 10px; font-family: Arial;'
            }),
        }


class RegistrationUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={'placeholder': 'Seu e-mail principal'})
    )

    class Meta:
        model= User
        fields = ['username', 'email']




