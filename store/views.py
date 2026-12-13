from django.shortcuts import render
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse

from .models import Category, Product
from .serializers import CategoryDetailSerializer, CategorySerializer, ProductSerializer

SORT_CHOICES = [
    ('', 'Featured'),
    ('price_low', 'Price: Low to High'),
    ('price_high', 'Price: High to Low'),
    ('newest', 'Newest First'),
    ('oldest', 'Oldest First'),
    ('name', 'Name: A to Z'),
]

SORT_FIELDS = {
    'price_low': 'price',
    'price_high': '-price',
    'newest': '-release_date',
    'oldest': 'release_date',
    'name': 'name',
}


def filter_products(params):
    products = Product.objects.all()

    category = params.get('category', '')
    brand = params.get('brand', '')
    search = params.get('search', '').strip()
    sort = params.get('sort', '')

    if category:
        products = products.filter(category__name__iexact=category)

    if brand:
        products = products.filter(brand__iexact=brand)

    if search:
        products = products.filter(name__icontains=search)

    if sort in SORT_FIELDS:
        products = products.order_by(SORT_FIELDS[sort])

    return products


def home(request):
    brands = Product.objects.values_list('brand', flat=True).distinct().order_by('brand')

    return render(request, 'store/home.html', {
        'products': filter_products(request.GET),
        'categories': Category.objects.all(),
        'brands': brands,
        'sort_choices': SORT_CHOICES,
        'selected_category': request.GET.get('category', ''),
        'selected_brand': request.GET.get('brand', ''),
        'selected_sort': request.GET.get('sort', ''),
        'search': request.GET.get('search', ''),
    })


@api_view(['GET'])
def api_root(request):
    return Response({
        'categories': reverse('category-list', request=request),
        'products': reverse('product-list', request=request),
    })


class CategoryList(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryDetail(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer


class ProductList(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return filter_products(self.request.query_params)


class ProductDetail(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer