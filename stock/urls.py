from django.urls import path
from .views import *

urlpatterns = [
    path('stock_list' ,StockListView.as_view(), name='stock_list'),
    path('create_stock',CreateStock.as_view(), name='create_stock'),
    path('update_stock/<str:pk>', UpdateStock.as_view(), name='update_stock'),
    path('delete_stock/<str:pk>',DeleteStock.as_view(), name='delete_stock'),
    path('create-stockitems/', StockItemCreateView.as_view(), name='create_stockitems'),
    path('stockitem-list/', StockItemListView.as_view(), name='stockitem_list'),

    path('create_category' ,CreateCategory.as_view(), name='create_category'),
    path('category_list' ,CategoryListView.as_view(), name='category_list'),
    path('delete-category/<str:pk>' ,DeleteCategory.as_view(), name='delete_category'),
    path('create_station' ,CreateStation.as_view(), name='create_station'),
    path('delete-station/<str:pk>',DeleteStation.as_view(), name='delete_station'),
    path('station_list' ,StationListView.as_view(), name='station_list'),
    path('create_supplier' ,CreateSupplier.as_view(), name='create_supplier'),
    path('delete-supplier/<str:pk>',DeleteSupplier.as_view(), name='delete_supplier'),
    path('supplier_list' ,SupplierListView.as_view(), name='supplier_list'),
    path('create-beneficiar' ,CreateBeneficiar.as_view(), name='create_beneficiar'),
    path('beneficiar-list' ,BeneficiarListView.as_view(), name='beneficiar_list'),
    path('delete-beneficiar/<str:pk>',DeleteBeneficiar.as_view(), name='delete_beneficiar'),

    
]

