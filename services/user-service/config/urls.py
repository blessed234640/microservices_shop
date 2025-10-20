from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def health_check(request):
    return JsonResponse({'status': 'healthy', 'service': 'user-service'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', health_check),# для того чтоб правильно запустить микросервис мы делаем контейнер и заупскаем его и нам надо убедиться в том что все микросервисы запустилось мы можем работать, наше приложение целостное по этому мы делаем HELTH_CHECK выделяем его в отдельную ссылку и если он давет нам ответ статус HELTHY, а елси бы были проблемы он бы этот статус не вернул 
    path('api/auth/', include('apps.authentication.urls')),
    path('api/users/', include('apps.users.urls')),
]