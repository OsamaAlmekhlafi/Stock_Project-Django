from django.contrib import admin
from .models import (
    Supplier, 
    Stock, 
    StockItem,
    Category, 
    Station, 
    Beneficiar
)

# Register your models here.

# admin.site.register(Stock)
# admin.site.register(StockItem)
admin.site.register(Category)
admin.site.register(Station)
admin.site.register(Supplier)
admin.site.register(Beneficiar)



class StockItemInline(admin.TabularInline):
    model = StockItem
    extra = 1  # Number of extra empty forms
    fields = ('stock', 'category', 'unit_of_measurement', 'initial_balance', 'current_quantity', )

@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ('name', 'stocker_name', 'phone_number', 'date', )
    search_fields = ('stocker_name', 'name')
    list_filter = ('date',)
    inlines = [StockItemInline]  # Include the inline for DamagedItems


# class Stock(admin.ModelAdmin):
#     # Fields to display in the admin list view
#     list_display = ('name', 'stocker_name', 'phone_number')
    
#     # Fields to enable search functionality
#     search_fields = ('name', 'stocker_name', 'phone_number')
    
#     # Ordering the list by name
#     ordering = ('name',)

class StockItemAdmin(admin.ModelAdmin):

    list_display = ('category', 'stock', 'unit_of_measurement', 'initial_balance', 'current_quantity')

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        # Filter by stock if necessary, e.g., based on logged-in user or other criteria
        # You can use the request object to pass a specific stock filter if needed
        return queryset

admin.site.register(StockItem, StockItemAdmin)
