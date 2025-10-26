from django.urls import path
from .views import *


urlpatterns = [
    path('create-incoming/', IncomingOperationCreateView.as_view(), name='create_incoming'),
    # path('operations/<int:pk>/', IncomingOperationDetailView.as_view(), name='incoming_operation_detail'),
    path('incoming_list/', IncomingOperationListView.as_view(), name='incoming_list'),
    path('incoming/<int:pk>/', IncomingOperationDetailView.as_view(), name='incoming-detail'),
    path('create-incomreturn/', IncomingReturnOperationCreateView.as_view(), name='create_incomreturn'),
    # path('create-incomreturn/<int:incoming_operation_id>/', IncomingReturnOperationCreateView.as_view(), name='create_incomreturn'),

    path('incomreturn-list/', IncomingReturnOperationListView.as_view(), name='incomreturn_list'),
    path('return-operations/<int:pk>/', IncomingReturnOperationDetailView.as_view(), name='incomreturn_detail'),

    # path('incoming/<int:pk>/', views.incoming_operation_detail, name='incoming-detail'),
    
    path('create_outgoing/', OutgoingOperationCreateView.as_view(), name='create_outgoing'),
    path('delete_outgoing/<int:pk>/', OutgoingOperationDeleteView.as_view(), name='delete_outgoing'),
    path('outgoings/', OutgoingOperationListView.as_view(), name='outgoing-list'),
    path('outgoing-return/create/<int:outgoing_operation_id>/', OutgoingReturnOperationCreateView.as_view(), name='create_outgoing_return'),
    path('outgoing-return-operation/list/', OutgoingReturnOperationListView.as_view(), name='outgoingreturn_list'),
    # path('get-outgoing-details/<int:outgoing_operation_id>/', get_outgoing_details, name='get_outgoing_details'),
    # path('get-outgoing-operation-data/<int:outgoing_operation_id>/', OutgoingReturnOperationCreateView.get_outgoing_operation_data, name='get_outgoing_operation_data'),

    
    path('reports/stock-movement/', StockMovementReportView.as_view(), name='stock_movement_report'),
    path('reports/stock-Status/', StockStatusReportView.as_view(), name='stock_status_report'),
    path('reports/category-movement/', CategoryMovementReportView.as_view(), name='category_movement_report'),
    path('reports/categorystatus-stock/', CategoryStockReportView.as_view(), name='category_stock_report'),
    path('reports/outgoingby-beneficiar/', OutgoingOperationsByBeneficiarReportView.as_view(), name='outgoing_beneficiar_report'),
    path('reports/incomingoperation-report/', IncomingOperationReportView.as_view(), name='incomingbysupplier_station_report'),


    path('stock-transfer/create/', StockTransferOperationCreateView.as_view(), name='create_stock_transfer_operation'),
    path('stock-transfer/list/', StockTransferOperationListView.as_view(), name='transfer_operation_list'),
    path('damage-operations/create/', DamageOperationCreateView.as_view(), name='create_damage_operation'),
    path('damage-operations/details/<int:pk>/', DamageOperationDetailView.as_view(), name='damage_operation_detail'),
    path('damage-operations/', DamageOperationListView.as_view(), name='damage_operation_list'),
    # path('damage-operation/<int:pk>/delete/', DamageOperationDeleteView.as_view(), name='delete_damage_operation'),

]

# from .views import StockTransferOperationCreateView, StockTransferOperationUpdateView

# urlpatterns = [
#     path('stock-transfer/create/', StockTransferOperationCreateView, name='create_stock_transfer_operation'),
#     path('stock-transfer/update/<int:pk>/', StockTransferOperationUpdateView, name='update_stock_transfer_operation'),
# ]
