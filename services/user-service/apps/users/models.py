from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    email = models.EmailField(unique=True) # уникальный email как так это главный индификатор людей 
    first_name = models.CharField(max_length=30)#
    last_name = models.CharField(max_length=30)

    USERNAME_FIELD = 'email' # при создании суперюзера у нас username поменется на email
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name'] # обязательные поля которые не могут быть пустые здесь username это по сути email  

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile') # с помощью OneToOneField мы наследуем от user 1 user 1 profile, models.CASCADE для тогдо, чтоб при удалении user profile удалился автоматически, это логично 
    phone = models.CharField(max_length=20, blank=True) 
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile of {self.user.email}"