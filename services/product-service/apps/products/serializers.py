from rest_framework import serializers
from .models import Category, Product


class CategorySerializer(serializers.ModelSerializer):
    products_count = serializers.SerializerMethodField()# количество товаров данной категории 

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'products_count', 'created_at']

    def get_products_count(self, obj):
        return obj.products.filter(is_active=True).count()
# Что происходит:

# Сериализует модель Category в JSON

# Добавляет вычисляемое поле products_count через SerializerMethodField

# get_products_count() метод считает количество активных товаров в категории

# Использует фильтр is_active=True для подсчета только активных товаров

class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_in_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'category', 'category_name',
            'stock_quantity', 'image_url', 'is_active', 'is_in_stock',
            'created_at', 'updated_at'
        ]
# Что происходит:

# Сериализует модель Product

# category_name - получает название категории через relation category.name

# is_in_stock - логическое поле (вероятно, вычисляется на основе stock_quantity)

# Поля read_only=True означают, что они только для чтения в API

class ProductDetailSerializer(ProductSerializer):
    category = CategorySerializer(read_only=True)

# Что происходит:

# Наследуется от ProductSerializer

# Переопределяет поле category - теперь вместо ID возвращает полный объект категории

# Используется для детального просмотра товара, когда нужна полная информация о категории

class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'name', 'description', 'price', 'category',
            'stock_quantity', 'image_url', 'is_active'
        ]
# Что происходит:

# Упрощенный сериализатор только для создания/обновления товаров

# Исключает вычисляемые и read-only поля (id, category_name, is_in_stock, даты)

# Содержит только поля, которые можно изменять при создании/редактировании

# Структура использования:
# Список категорий → CategorySerializer

# Список товаров → ProductSerializer

# Детали товара → ProductDetailSerializer

# Создание/обновление товара → ProductCreateUpdateSerializer

# Такое разделение позволяет оптимизировать запросы - для списков используется легковесная сериализация, а для деталей - полная информация со связанными объектами.