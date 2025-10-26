import django_filters 
from .models import *

class IncomingOperationFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = IncomingOperation
        fields = ['supplier']

class OutgoingOperationFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = OutgoingOperation
        fields = ['beneficiar']

class DamageOperationFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr= 'icontains')
    class Meta:
        model = DamageOperation
        fields = ['stock']

# class DamageOperationFilter(django_filters.FilterSet):
#     name = django_filters.CharFilter(lookup_expr= 'icontains')
#     class Meta:
#         model = DamageOperation
#         fields = ['date']