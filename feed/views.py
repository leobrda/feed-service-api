from django.contrib.messages.context_processors import messages
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Post, Profile
from .forms import PostForm


def feed_home(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Sua publicação foi compartilhada com sucesso!')
            return redirect('feed_home')
    else:
        form = PostForm()

    usuarios_seguidos = request.user.profile.following.all()
    posts = Post.objects.filter(author__in=[perfil.user for perfil in usuarios_seguidos]) | Post.objects.filter(author=request.user)
    posts = posts.select_related('author')

    return render(request, 'feed/home.html', {
        'posts': posts,
        'form': form,
    })
