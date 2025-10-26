from django import forms
from .models import *

class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = ['name', 'stocker_name','phone_number']

from django import forms
from .models import StockItem

class StockItemForm(forms.ModelForm):
    class Meta:
        model = StockItem
        fields = ['stock', 'category', 'unit_of_measurement', 'initial_balance', 'current_quantity']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['stock'].empty_label = 'Select Stock'
        self.fields['stock'].widget.attrs.update({'class': 'form-control'})
        
        self.fields['category'].empty_label = 'Select Category'
        self.fields['category'].widget.attrs.update({'class': 'form-control'})
        
        self.fields['unit_of_measurement'].widget.attrs.update({'class': 'form-control'})
        
        self.fields['initial_balance'].widget.attrs.update({'class': 'form-control', 'min': '0'})
        
        self.fields['current_quantity'].widget.attrs.update({'class': 'form-control', 'min': '0'})


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class StationForm(forms.ModelForm):
    class Meta:
        model = Station
        fields = ['name','address']

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['full_name', 'phone_number']  

     
class BeneficiarForm(forms.ModelForm):
    class Meta:
        model = Beneficiar
        fields = ['full_name', 'phone_number']       