from django import forms
from .models import  IncomingOperation, IncomingItem, IncomingReturnOperation, IncomingReturnedItem
from .models import  *
from stock.models import *
from django.forms import formset_factory
# from django.core.exceptions import ValidationError
from django.forms import inlineformset_factory
# from django.forms import modelformset_factory
from django.utils.translation import gettext as _






# class IncomingOperationForm(forms.ModelForm):
#     class Meta:
#         model = IncomingOperation
#         fields = ['stock', 'date', 'paper_number', 'supplier', 'station', 'supply_order_number', 
#                   'deliverer_name', 'deliverer_id_number', 'receiver_name', 'receiver_id_number', 'statement',]

# class IncomingItemForm(forms.ModelForm):
#     class Meta:
#         model = IncomingItem
#         fields = ['operation', 'category', 'quantity', 'notes']

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         if 'operation' in self.initial:
#             self.fields['operation'].widget = forms.HiddenInput()

# from django import forms
# from .models import IncomingOperation, IncomingItem, Category

class IncomingOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['stock'].empty_label = 'Select'
        self.fields['supplier'].empty_label = 'Select'
        self.fields['station'].empty_label = 'Select'
        self.fields['stock'].queryset = Stock.objects.filter(is_deleted=False) 
        self.fields['supplier'].queryset = Supplier.objects.filter(is_deleted=False)  
        self.fields['station'].queryset = Station.objects.filter(is_deleted=False) 

        self.fields['stock'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        # self.fields['date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date', 'required': 'true'}) ,timezone.now().date()
        self.fields['date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'pattern': '[0-5]{5}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['supplier'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['station'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['supply_order_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'required': 'true'})
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    def clean_incoming_date(self):
        date = self.cleaned_data.get('date')
        from datetime import date
        today = date.today()
        
        # شرط: منع اختيار تاريخ المستقبل
        if date > today:
            raise forms.ValidationError("The Incoming date cannot be in the future (tomorrow or later).")
        
        # الشرط يسمح بالتاريخ الحالي أو قبل ذلك
        return date

    class Meta:
        model = IncomingOperation
        fields = ['stock', 'date', 'paper_number', 'supplier', 'station', 'supply_order_number', 'deliverer_name', 'deliverer_id_number', 'receiver_name', 'receiver_id_number', 'statement']


class IncomingItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select'
        self.fields['category'].queryset = Category.objects.filter(is_deleted=False)
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = IncomingItem
        fields = ['category', 'quantity', 'notes']

IncomingItemFormset = formset_factory(IncomingItemForm, extra=1)



class IncomingReturnOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['incoming_operation'].empty_label = 'Select Incoming Operation'
        self.fields['incoming_operation'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'pattern': '[0-9]{5}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    class Meta:
        model = IncomingReturnOperation
        fields = [
            'incoming_operation', 'return_date',  
            'paper_number', 'deliverer_name', 'deliverer_id_number', 
            'receiver_name', 'receiver_id_number', 'statement'
        ]


from .models import IncomingReturnedItem

class IncomingReturnedItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].empty_label = 'Select'
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['returned_quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['expected_return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['actual_return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        # self.fields['expected_return_date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date'})
        # self.fields['actual_return_date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date'})
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = IncomingReturnedItem
        fields = ['category', 'returned_quantity', 'expected_return_date', 'actual_return_date', 'notes']


IncomingReturnedItemFormset = formset_factory(IncomingReturnedItemForm, extra=1)






# Form for the main OutgoingOperation details
class OutgoingOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['stock'].empty_label = 'Select'
        self.fields['beneficiar'].empty_label = 'Select'
        self.fields['stock'].queryset = Stock.objects.filter(is_deleted=False)  # تخصيص الحقل هنا
        self.fields['stock'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        # self.fields['date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date', 'required': 'true'})
        self.fields['date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control','maxlength': '5','pattern' : '[0-5]{5}','title' : 'Numbers only', 'required': 'true'})
        self.fields['beneficiar'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['beneficiar'].queryset = Beneficiar.objects.filter(is_deleted=False)  
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control','maxlength': '9','pattern' : '[0-9]{9}','title' : 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control','maxlength': '9','pattern' : '[0-9]{9}','title' : 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    def clean_outgoing_date(self):
        date = self.cleaned_data.get('date')
        from datetime import date
        today = date.today()
        
        # شرط: منع اختيار تاريخ المستقبل
        if date > today:
            raise forms.ValidationError("The Outgoing date cannot be in the future (tomorrow or later).")
        
        # الشرط يسمح بالتاريخ الحالي أو قبل ذلك
        return date

    class Meta:
        model = OutgoingOperation
        fields = ['stock', 'date', 'paper_number', 'beneficiar', 'deliverer_name', 'deliverer_id_number', 'receiver_name', 'receiver_id_number', 'statement']

# Form for individual OutgoingItem
class OutgoingItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select'
        self.fields['category'].queryset = Category.objects.filter(is_deleted=False)

        # self.fields['category'].queryset = Category.objects.all()
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['transfer_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['actual_transfer_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = OutgoingItem
        fields = ['category', 'quantity', 'transfer_date', 'actual_transfer_date', 'notes']

OutgoingItemFormset = inlineformset_factory(OutgoingOperation, OutgoingItem, form=OutgoingItemForm, extra=1)

from django import forms
from django.forms import inlineformset_factory
from .models import OutgoingReturnOperation, OutgoingReturnedItem

# class OutgoingReturnOperationForm(forms.ModelForm):
#     class Meta:
#         model = OutgoingReturnOperation
#         fields = ['return_date', 'paper_number', 'deliverer_name', 'deliverer_id_number', 'receiver_name', 'receiver_id_number', 'statement']

# class OutgoingReturnedItemForm(forms.ModelForm):
#     class Meta:
#         model = OutgoingReturnedItem
#         fields = ['category', 'returned_quantity', 'expected_return_date', 'actual_return_date', 'notes']

# OutgoingReturnedItemFormSet = inlineformset_factory(
#     OutgoingReturnOperation, OutgoingReturnedItem,
#     form=OutgoingReturnedItemForm,
#     extra=1,
# )


class OutgoingReturnOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        used_operations = OutgoingReturnOperation.objects.values_list('outgoing_operation_id', flat=True)
        self.fields['outgoing_operation'].queryset = OutgoingOperation.objects.exclude(id__in=used_operations)
        
        self.fields['outgoing_operation'].empty_label = 'Select Outgoing Operation'
        self.fields['outgoing_operation'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'pattern': '[0-9]{5}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    def clean_return_date(self):
        return_date = self.cleaned_data.get('return_date')
        from datetime import date
        today = date.today()
        
        # شرط: منع اختيار تاريخ المستقبل
        if return_date > today:
            raise forms.ValidationError("The Returned date cannot be in the future (tomorrow or later).")
        
        # الشرط يسمح بالتاريخ الحالي أو قبل ذلك
        return return_date

    class Meta:
        model = OutgoingReturnOperation
        fields = [
            'outgoing_operation', 'return_date',  
            'paper_number', 'deliverer_name', 'deliverer_id_number', 
            'receiver_name', 'receiver_id_number', 'statement'
        ]


from .models import IncomingReturnedItem

class OutgoingReturnedItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select'
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['returned_quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['expected_return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['actual_return_date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        # self.fields['expected_return_date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date'})
        # self.fields['actual_return_date'].widget.attrs.update({'class': 'textinput form-control', 'type': 'date'})
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = OutgoingReturnedItem
        fields = ['category', 'returned_quantity', 'expected_return_date', 'actual_return_date', 'notes']


OutgoingReturnedItemFormSet = formset_factory(OutgoingReturnedItemForm, extra=1)



from django import forms
from .models import Category

# class StockReportForm(forms.Form):
#     stock = forms.ModelChoiceField(queryset=Stock.objects.all())

class StockReportForm(forms.Form):
    
    stock = forms.ModelChoiceField(queryset=Stock.objects.all(), empty_label='Select Stock')
    start_date = forms.DateField(label="From Date ", widget=forms.DateInput(attrs={'type': 'date'}))
    end_date = forms.DateField(label="To Date ", widget=forms.DateInput(attrs={'type': 'date'}))

class CategoryReportForm(forms.Form):
    
    category = forms.ModelChoiceField(queryset=Category.objects.all(), empty_label='Select Category')
    # start_date = forms.DateField(label="From Date ", widget=forms.DateInput(attrs={'type': 'date'}))
    # end_date = forms.DateField(label="To Date ", widget=forms.DateInput(attrs={'type': 'date'}))
from django import forms

class BeneficiaryReportForm(forms.Form):
    beneficiar = forms.ModelChoiceField(queryset=Beneficiar.objects.all(), label="اختر المستفيد")

from django import forms
from .models import Supplier, Station

class IncomingReportForm(forms.Form):
    supplier = forms.ModelChoiceField(queryset=Supplier.objects.all(), required=False, label="المورد")
    station = forms.ModelChoiceField(queryset=Station.objects.all(), required=False, label="المحطة")
    
    def clean(self):
        cleaned_data = super().clean()
        supplier = cleaned_data.get("supplier")
        station = cleaned_data.get("station")
        
        # تأكد من اختيار مورد أو محطة
        if not supplier and not station:
            raise forms.ValidationError("يرجى اختيار مورد أو محطة.")
        return cleaned_data



# Damage oparation

class DamageOperationForm(forms.ModelForm):
    class Meta:
        model = DamageOperation
        fields = '__all__'  # Or specify the fields explicitly


class DamageOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['stock'].empty_label = 'Select'
        self.fields['stock'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['stock'].queryset = Stock.objects.filter(is_deleted=False)

        # self.fields['from_stock'].queryset = Stock.objects.filter(is_deleted=False) 
        # self.fields['to_stock'].queryset = Stock.objects.filter(is_deleted=False) 
        self.fields['date'] = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'}))
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'pattern': '[0-5]{5}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    def clean_damage_date(self):
        date = self.cleaned_data.get('date')
        from datetime import date
        today = date.today()
        
        # شرط: منع اختيار تاريخ المستقبل
        if date > today:
            raise forms.ValidationError("The Damage date cannot be in the future (tomorrow or later).")
        
        # الشرط يسمح بالتاريخ الحالي أو قبل ذلك
        return date

    class Meta:
        model = DamageOperation
        fields = ['stock','date', 'paper_number', 
                  'deliverer_name', 'deliverer_id_number', 'receiver_name', 
                  'receiver_id_number', 'statement']
        

class DamagedItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select'
        self.fields['category'].queryset = Category.objects.filter(is_deleted=False)
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['damage_quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['reason'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = DamagedItem
        fields = ['category', 'damage_quantity','reason' ,'notes']

DamagedItemFormset = formset_factory(DamagedItemForm, extra=1)



# class DamagedItemForm(forms.ModelForm):
#     class Meta:
#         model = DamagedItem
#         fields = '__all__'  # Or specify the fields explicitly

# Using formsets to handle multiple damaged items
# from django.forms import inlineformset_factory

# DamagedItemFormSet = inlineformset_factory(
    
#     DamageOperation,
#     DamagedItem,
#     form=forms.ModelForm,
#     fields = ('category', 'damage_quantity', 'reason', 'notes' ),
#     extra=1
#     )




from django import forms
from django.forms import inlineformset_factory
from .models import StockTransferOperation

# Main form for Stock Transfer Operation

class StockTransferOperationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['from_stock'].empty_label = 'Select'
        self.fields['to_stock'].empty_label = 'Select'
        self.fields['from_stock'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['to_stock'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})

        # self.fields['from_stock'].queryset = Stock.objects.filter(is_deleted=False) 
        # self.fields['to_stock'].queryset = Stock.objects.filter(is_deleted=False) 
        self.fields['transfer_date'] = forms.DateField(
            widget=forms.DateInput(attrs={'class': 'textinput form-control', 'type': 'date', 'required': 'true'})
        )
        self.fields['paper_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '5', 'pattern': '[0-5]{5}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['deliverer_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['deliverer_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['receiver_name'].widget.attrs.update({'class': 'textinput form-control','pattern': '[a-zA-Z\u0600-\u06FF\\s]{1,50}',  'title': 'Arabic, Alphabets, and Spaces only','required': 'true'})
        self.fields['receiver_id_number'].widget.attrs.update({'class': 'textinput form-control', 'maxlength': '9', 'pattern': '[0-9]{9}', 'title': 'Numbers only', 'required': 'true'})
        self.fields['statement'].widget.attrs.update({'class': 'textinput form-control', 'rows': '4'})

    def clean_transfer_date(self):
        transfer_date = self.cleaned_data.get('transfer_date')
        from datetime import date
        today = date.today()
        
        # شرط: منع اختيار تاريخ المستقبل
        if transfer_date > today:
            raise forms.ValidationError(_("The transfer date cannot be in the future (tomorrow or later)."))
        
        # الشرط يسمح بالتاريخ الحالي أو قبل ذلك
        return transfer_date

    class Meta:
        model = StockTransferOperation
        fields = ['from_stock', 'to_stock', 'transfer_date', 'paper_number', 
                  'deliverer_name', 'deliverer_id_number', 'receiver_name', 
                  'receiver_id_number', 'statement']


class TransferredItemForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].empty_label = 'Select'
        self.fields['category'].queryset = Category.objects.filter(is_deleted=False)
        self.fields['category'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['transferred_quantity'].widget.attrs.update({'class': 'textinput form-control', 'min': '0', 'required': 'true'})
        self.fields['reason'].widget.attrs.update({'class': 'textinput form-control', 'required': 'true'})
        self.fields['notes'].widget.attrs.update({'class': 'textinput form-control', 'rows': '2'})

    class Meta:
        model = TransferredItem
        fields = ['category', 'transferred_quantity','reason' ,'notes']

TransferredItemFormset = formset_factory(TransferredItemForm, extra=1)

