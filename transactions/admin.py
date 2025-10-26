from django.contrib import admin
from stock.models import *
from .models import *
from django.utils.translation import gettext_lazy as _
# from .forms import IncomingReturnedItemForm
from import_export.admin import ImportExportModelAdmin




# class IncomingReturnedItemAdmin(admin.ModelAdmin):
#     form = IncomingReturnedItemForm

# admin.site.register(IncomingReturnedItem, IncomingReturnedItemAdmin)

# admin.site.register(ImportExportModelAdmin)


class IncomingItemInline(admin.TabularInline):
    model = IncomingItem
    extra = 1  # Number of extra empty forms
    fields = ('category', 'quantity', 'notes', )

@admin.register(IncomingOperation)
class IncomingOperationAdmin(ImportExportModelAdmin):
    pass
# class IncomingOperationAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'paper_number', 'supplier', 'station', 'supply_order_number', 'deliverer_name', 'deliverer_id_number', 'receiver_name', )
    search_fields = ('paper_number', 'deliverer_name', 'receiver_name')
    list_filter = ('date',)
    inlines = [IncomingItemInline]  # Include the inline for DamagedItems


class OutgoingItemInline(admin.TabularInline):
    model = OutgoingItem
    extra = 1  # Number of extra empty forms
    fields = ('operation', 'category', 'quantity', 'transfer_date', 'actual_transfer_date', 'notes' )

@admin.register(OutgoingOperation)
class OutgoingOperationAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'paper_number', 'beneficiar', 'deliverer_name', 'deliverer_id_number', 'receiver_name', 'receiver_id_number', 'statement', )
    search_fields = ('paper_number', 'deliverer_name', 'receiver_name')
    list_filter = ('date',)
    inlines = [OutgoingItemInline]  # Include the inline for DamagedItems



class IncomingReturnedItemInline(admin.TabularInline):
    model = IncomingReturnedItem
    extra = 1  # Number of extra empty forms
    fields = ('category', 'returned_quantity',  'expected_return_date', 'actual_return_date', 'notes' )

@admin.register(IncomingReturnOperation)
class IncomingReturnOperationAdmin(admin.ModelAdmin):
    list_display = ('incoming_operation', 'return_date', 'date', 'stock', 'supplier', 'station', 'paper_number')
    readonly_fields = ('date', 'stock', 'supplier', 'station')
    list_filter = ('return_date',)

    inlines = [IncomingReturnedItemInline] 

    def date(self, obj):
        return obj.incoming_operation.date

    def stock(self, obj):
        return obj.incoming_operation.stock

    def supplier(self, obj):
        return obj.incoming_operation.supplier

    def station(self, obj):
        return obj.incoming_operation.station

    # Display names in admin
    date.short_description = 'Date'
    stock.short_description = 'Stock'
    supplier.short_description = 'Supplier'
    station.short_description = 'Station'

class OutgoingReturnedItemInline(admin.TabularInline):
    model = OutgoingReturnedItem
    extra = 1  # Number of extra empty forms
    fields = ('category', 'returned_quantity',  'expected_return_date', 'actual_return_date', 'notes' )

@admin.register(OutgoingReturnOperation)
class OutgoingReturnOperationAdmin(admin.ModelAdmin):
    list_display = ('outgoing_operation', 'return_date', 'outgoing_date', 'stock', 'beneficiar',  'paper_number')
    readonly_fields = ('outgoing_date', 'stock', 'beneficiar')
    inlines = [OutgoingReturnedItemInline] 


# class DamagedItemInline(admin.TabularInline):
#     model = DamagedItem
#     extra = 1  # Number of extra empty forms
#     fields = ('category', 'damage_quantity', 'reason')  # Fields to display

@admin.register(DamageOperation)
class DamageOperationAdmin(admin.ModelAdmin):
    list_display = ('stock', 'date', 'paper_number', 'deliverer_name', 'receiver_name')
    search_fields = ('paper_number', 'deliverer_name', 'receiver_name')
    list_filter = ('date',)
    # inlines = [DamagedItemInline]  # Include the inline for DamagedItems


# Transfer 


# class TransferredItemInline(admin.TabularInline):
#     model = TransferredItem
#     extra = 1
#     fields = ['category', 'transferred_quantity', 'reason', 'notes' ]

# @admin.register(StockTransferOperation)
class StockTransferOperationAdmin(admin.ModelAdmin):
    list_display = ('from_stock', 'to_stock', 'transfer_date', 'paper_number', 'deliverer_name', 'receiver_name')
    search_fields = ('from_stock__name', 'to_stock__name', 'paper_number', 'deliverer_name', 'receiver_name')
    list_filter = ('transfer_date',)
    # inlines = [TransferredItemInline] 

admin.site.register(StockTransferOperation, StockTransferOperationAdmin)

# @admin.register(TransferredItem)
# class TransferredItemAdmin(admin.ModelAdmin):
#     list_display = ('transfer_operation', 'category', 'transferred_quantity', 'reason')
#     search_fields = ('item__name', 'transfer_operation__paper_number')
#     list_filter = ('transfer_operation__transfer_date',)


# # Register your models here.
# admin.site.register(IncomingOperation)
# admin.site.register(IncomingItem)

# admin.site.register(OutgoingOperation)
# admin.site.register(OutgoingItem)
# admin.site.register(IncomingReturnOperation)
# admin.site.register(IncomingReturnedItem)
# admin.site.register(OutgoingReturnOperation)
# admin.site.register(OutgoingReturnedItem)
# admin.site.register(IncomingOperation)
# admin.site.register(IncomingOperation)

