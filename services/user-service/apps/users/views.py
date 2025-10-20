from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import User, UserProfile
from .serializers import (
    UserWithProfileSerializer,
    UserProfileSerializer,
    UserRegistrationSerializer,
)
class RegisterView(generics.CreateAPIView): #создание объекта
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny] #явно разрешаем без авторизации 

class ProfileView(generics.RetrieveAPIView): # получение одного объекта
    serializer_class = UserWithProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user
    
class ProfileUpdateView(generics.UpdateAPIView): #обновление объекта
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, created = UserProfile.objects.get_or_create(user=self.request.user)
        return profile
    
# ListAPIView - только для чтения списка
# DestroyAPIView - удаление объекта
# ListCreateAPIView - список + создание
# RetrieveUpdateAPIView - получение + обновление
# RetrieveDestroyAPIView - получение + удаление
# RetrieveUpdateDestroyAPIView - полный CRUD для одного объекта