from rest_framework import generics, filters, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Category, Product
from .serializers import (
    CategorySerializer, ProductSerializer,
    ProductDetailSerializer, ProductCreateUpdateSerializer
)


class CategoryListView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']

# Что происходит:
# ListCreateAPIView - предоставляет GET (список) и POST (создание) методы
# Базовый queryset - все категории
# Использует CategorySerializer для сериализации
# Подключает поиск по полям name и description
# URL пример: GET /categories/?search=electronics

class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_field = 'slug'

#     Что происходит:
# RetrieveUpdateDestroyAPIView - предоставляет GET (детали), PUT/PATCH (обновление), DELETE (удаление)
# Использует slug вместо id для поиска категории
# URL пример: GET /categories/electronics/

class ProductListView(generics.ListCreateAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_active']
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'created_at']
    ordering = ['-created_at']

# Что происходит:
# Базовый queryset - только активные товары (is_active=True)
# Подключает три системы фильтрации:
# DjangoFilterBackend - точная фильтрация по категории и статусу
# SearchFilter - поиск по названию и описанию
# OrderingFilter - сортировка по полям
# Сортировка по умолчанию: новые первыми (-created_at)

    def get_queryset(self):
        queryset = super().get_queryset()

        # Фильтр по цене
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')

        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        # Фильтр по наличию
        in_stock = self.request.query_params.get('in_stock')
        if in_stock and in_stock.lower() == 'true':
            queryset = queryset.filter(stock_quantity__gt=0)

        return queryset
    
# Примеры URL:
# GET /products/?category=1&min_price=100&max_price=500
# GET /products/?search=phone&ordering=price
# GET /products/?in_stock=true

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ProductCreateUpdateSerializer
        return ProductSerializer
    
#     Что происходит:
# Для GET запросов (список) используется ProductSerializer
# Для POST запросов (создание) используется ProductCreateUpdateSerializer

class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ProductCreateUpdateSerializer
        return ProductDetailSerializer

# Что происходит:
# Для GET запросов используется ProductDetailSerializer (с полной информацией о категории)
# Для PUT/PATCH запросов используется ProductCreateUpdateSerializer (только изменяемые поля)

@api_view(['POST'])
def reserve_product(request, product_id):
    """Резервирование товара для заказа"""
    try:
        product = Product.objects.get(id=product_id)
        quantity = request.data.get('quantity', 1)

        if product.reserve_quantity(quantity):
            return Response({
                'success': True,
                'message': f'Reserved {quantity} units of {product.name}',
                'remaining_stock': product.stock_quantity
            })
        else:
            return Response({
                'success': False,
                'message': 'Insufficient stock',
                'available_stock': product.stock_quantity
            }, status=status.HTTP_400_BAD_REQUEST)

    except Product.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Product not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
#     Что происходит:
# Резервирует указанное количество товара
# Вызывает метод reserve_quantity() модели Product
# Возвращает успех или ошибку при недостатке товара

@api_view(['POST'])
def release_product(request, product_id):
    """Освобождение зарезервированного товара"""
    try:
        product = Product.objects.get(id=product_id)
        quantity = request.data.get('quantity', 1)

        product.release_quantity(quantity)
        return Response({
            'success': True,
            'message': f'Released {quantity} units of {product.name}',
            'current_stock': product.stock_quantity
        })

    except Product.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Product not found'
        }, status=status.HTTP_404_NOT_FOUND)

# Что происходит:
# Освобождает зарезервированный товар
# Вызывает метод release_quantity() модели Product

@api_view(['GET'])
def check_availability(request, product_id):
    """Проверка наличия товара"""
    try:
        product = Product.objects.get(id=product_id)
        quantity = int(request.query_params.get('quantity', 1))

        return Response({
            'product_id': product.id,
            'name': product.name,
            'price': str(product.price),
            'available': product.stock_quantity >= quantity,
            'stock_quantity': product.stock_quantity,
            'requested_quantity': quantity
        })

    except Product.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Product not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
#     Что происходит:
# Проверяет доступность товара в нужном количестве
# Использует query parameters для получения количества
# URL пример: GET /products/1/check_availability/?quantity=5




# GET    /categories/           - список категорий
# POST   /categories/           - создание категории
# GET    /categories/{slug}/    - детали категории
# PUT    /categories/{slug}/    - обновление категории
# DELETE /categories/{slug}/    - удаление категории

# GET    /products/             - список товаров
# POST   /products/             - создание товара
# GET    /products/{id}/        - детали товара
# PUT    /products/{id}/        - обновление товара
# DELETE /products/{id}/        - удаление товара

# POST   /products/{id}/reserve/          - резервирование
# POST   /products/{id}/release/          - освобождение
# GET    /products/{id}/check_availability/ - проверка наличия