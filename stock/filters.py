import django_filters 
from .models import *


class StockFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = Stock
        fields = ['name']

# class StockItemFilter(django_filters.FilterSet):
#     name = django_filters.CharFilter(lookup_expr= 'icontains')
#     class Meta:
#         model = StockItem
#         fields = ['stock']

    
class CategoryFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = Category
        fields = ['name']


class StationFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = Station
        fields = ['name']

class SupplierFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = Supplier
        fields = ['full_name']

class BeneficiarFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = Beneficiar
        fields = ['full_name']