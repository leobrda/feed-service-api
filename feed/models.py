from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    following = models.ManyToManyField('self', symmetrical=False, related_name='followers', blank=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"


class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    content = models.TextField(max_length=280)  # Limite de caracteres estilo Twitter
    image = CloudinaryField('image', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)  # Salva a data/hora automático

    class Meta:
        ordering = ['-created_at']  # Faz o banco entregar do mais recente pro mais antigo

    def __str__(self):
        return f"Post de {self.author.username} em {self.created_at.strftime('%Y')}"


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Notificação para {self.user.username} no post {self.post.id}'


