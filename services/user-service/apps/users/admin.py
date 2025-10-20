from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile

# Кастомный класс для отображения UserProfile inline в админке User
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False  # Нельзя удалять профиль отдельно от пользователя
    verbose_name_plural = 'User Profile'
    # Поля, которые можно редактировать inline
    fields = ('phone', 'address', 'date_of_birth', 'created_at', 'updated_at')
    readonly_fields = ('created_at', 'updated_at')  # Эти поля только для чтения

# Кастомная конфигурация для отображения User в админке
class CustomUserAdmin(UserAdmin):
    # Порядок полей при создании пользователя
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )
    
    # Порядок полей при редактировании пользователя
    fieldsets = (
        (None, {'fields': ('email', 'username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name')}),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Поля, которые отображаются в списке пользователей
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_staff', 'is_active')
    
    # Поля, по которым можно производить поиск
    search_fields = ('email', 'username', 'first_name', 'last_name')
    
    # Поля, по которым можно фильтровать
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    
    # Порядок сортировки по умолчанию
    ordering = ('email',)
    
    # Добавляем UserProfile как inline
    inlines = (UserProfileInline,)

# Конфигурация для UserProfile в админке
class UserProfileAdmin(admin.ModelAdmin):
    # Поля, которые отображаются в списке профилей
    list_display = ('user', 'phone', 'date_of_birth', 'created_at', 'updated_at')
    
    # Поля, по которым можно производить поиск
    search_fields = ('user__email', 'user__username', 'user__first_name', 'user__last_name', 'phone')
    
    # Поля, по которым можно фильтровать
    list_filter = ('date_of_birth', 'created_at', 'updated_at')
    
    # Поля, которые можно редактировать прямо из списка
    list_editable = ('phone',)
    
    # Поля только для чтения
    readonly_fields = ('created_at', 'updated_at')
    
    # Группировка полей в форме редактирования
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Contact Information', {
            'fields': ('phone', 'address')
        }),
        ('Personal Information', {
            'fields': ('date_of_birth',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)  # Сворачиваемая секция
        }),
    )

# Регистрация моделей в админке
admin.site.register(User, CustomUserAdmin)
admin.site.register(UserProfile, UserProfileAdmin)

# Опционально: можно изменить заголовок админки
admin.site.site_header = "User Management Administration"
admin.site.site_title = "User Management Admin"
admin.site.index_title = "Welcome to User Management Admin"