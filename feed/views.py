from django.contrib.messages.context_processors import messages
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import ObjectDoesNotExist
from .models import Post, Profile, Notification
from .forms import PostForm, RegistrationUsuarioForm
import re


@login_required
def feed_home(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()

            mencoes = re.findall(r'@(\w+)', post.content)
            for username in mencoes:
                try:
                    usuario_mencionado = User.objects.get(username__iexact=username)
                    if usuario_mencionado != request.user:
                        Notification.objects.create(user=usuario_mencionado, post=post)
                except User.DoesNotExist:
                    pass

            messages.success(request, 'Sua publicação foi compartilhada com sucesso!')
            return redirect('feed_home')
    else:
        form = PostForm()

    try:
        usuarios_seguidos = request.user.profile.following.all()
        posts = Post.objects.filter(author__in=[perfil.user for perfil in usuarios_seguidos]) | Post.objects.filter(author=request.user)
    except ObjectDoesNotExist:
        posts = Post.objects.filter(author=request.user)

    posts = posts.select_related('author')

    return render(request, 'feed/home.html', {
        'posts': posts,
        'form': form,
    })


@login_required
def lista_notificações(request):
    notificacoes = Notification.objects.filter(user=request.user)
    return render(request, 'feed/notificacoes.html', {'notificacoes': notificacoes})


def registrar_usuario(request):
    if request.method == 'POST':
        form = RegistrationUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()

            username = form.cleaned_data.get('username')
            messages.success(request, f'Conta criada com sucesso para {username}!')
            return redirect('login')
    else:
        form = RegistrationUsuarioForm()

    return render(request, 'feed/registrar.html', {'form': form})
