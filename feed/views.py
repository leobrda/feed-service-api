from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Post, Profile


def feed_home(request):
    usuarios_seguidos = request.user.profile.following.all()
    posts = Post.objects.filter(author__in=[perfil.user for perfil in usuarios_seguidos])
    posts = posts.select_related('author')

    return render(request, 'feed/home.html', {'posts': posts})
