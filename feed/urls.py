from django.urls import path
from . import views

urlpatterns = [
    path('', views.feed_home, name='feed_home'),
    path('notificacoes/', views.lista_notificações, name='lista_notificacoes'),
]