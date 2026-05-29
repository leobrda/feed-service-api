from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from feed import views as feed_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('feed.urls')),

    path('registrar/', feed_views.registrar_usuario, name='registrar'),
    path('login/', auth_views.LoginView.as_view(template_name='feed/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='feed/logout.html'),name='logout'),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)