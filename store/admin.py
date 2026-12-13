from django.contrib import admin

from .models import Category, Product


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'category', 'price', 'stock', 'release_date')
    list_filter = ('category', 'brand')
    search_fields = ('name', 'brand')


admin.site.register(Category)
admin.site.register(Product, ProductAdmin)