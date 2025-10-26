from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import (
    View,   
    CreateView, 
    UpdateView
)

from .models import *
from .filters import *
from .forms import *
from django_filters.views import FilterView 
# from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.utils.translation import gettext as _



# Create your views here.


class StockListView(FilterView):
    filterset_class = StockFilter
    queryset = Stock.objects.filter(is_deleted=False)
    template_name = 'inventory.html'
    context_object_name = 'stocks'
    paginate_by = 5    




    
class CreateStock(SuccessMessageMixin,CreateView):                                 
    model = Stock                                                                       
    form_class = StockForm                                                              
    template_name = "create_stock.html"                                                 
    success_url = '/'                                                         
    success_message = _("Stock has been created successfully")                             

    # def get_context_data(self, **kwargs):                                             
    #     context = super().get_context_data(**kwargs)
    #     context["title"] = 'New Stock'
    #     context["savebtn"] = 'Add to Stock'
    #     return context       


class UpdateStock(SuccessMessageMixin, UpdateView):                                 # updateview class to edit stock, mixin used to display message
    model = Stock                                                                       # setting 'Stock' model as model
    form_class = StockForm                                                              # setting 'StockForm' form as form
    template_name = "update_stock.html"                                                   # 'edit_stock.html' used as the template
    success_url = '/stock/stock_list'                                                          # redirects to 'inventory' page in the url after submitting the form
    success_message = _("Stock has been updated successfully")                             # displays message when form is submitted

    # def get_context_data(self, **kwargs):                                               # used to send additional context
    #     context = super().get_context_data(**kwargs)
    #     context["title"] = 'Edit Stock'
    #     context["savebtn"] = 'Update Stock'
    #     context["delbtn"] = 'Delete Stock'
    #     return context


# class DeleteStock(View):                                                            # view class to delete stock
#     template_name = "delete_stock.html"                                                 # 'delete_stock.html' used as the template
#     success_message = "Stock has been deleted successfully"                             # displays message when form is submitted
    
#     def get(self, request, pk):
#         stock = get_object_or_404(Stock, pk=pk)
#         return render(request, self.template_name, {'stock' : stock})

#     def post(self, request, pk):  
#         stock = get_object_or_404(Stock, pk=pk)
#         stock.is_deleted = True
#         stock.save()                                               
#         messages.success(request, self.success_message)
#         return redirect('stock_list')
class DeleteStock(View):  # view class to delete stock
    template_name = "delete_stock.html"  # 'delete_stock.html' used as the template
    success_message = _("Stock has been deleted successfully")  # displays message when form is submitted

    def get(self, request, pk):
        stock = get_object_or_404(Stock, pk=pk)
        return render(request, self.template_name, {'stock': stock})

    def post(self, request, pk):
        stock = get_object_or_404(Stock, pk=pk)

        # تحقق مما إذا كانت هناك عناصر مرتبطة بالمخزون
        if stock.items.exists():
            messages.warning(request, _("Cannot delete the stock as it has associated items."))
            return redirect('stock_list')  # استبدل بالاسم الصحيح للعرض

        # الحذف الناعم
        stock.is_deleted = True
        stock.save()
        messages.success(request, self.success_message)
        return redirect('stock_list')



class StockItemListView(ListView):
    model = StockItem
    # filterset_class = StockItemFilter
    # queryset = StockItem.objects.filter(is_deleted=False)
    template_name = 'StockItems/stockitems_list.html'
    context_object_name = 'stockitems'
    paginate_by = 10    

from django.views.generic import CreateView, UpdateView, ListView
from django.urls import reverse_lazy
from .models import StockItem
from .forms import StockItemForm  # افترض أن النموذج تم إنشاؤه مسبقًا

class StockItemCreateView(CreateView):
    model = StockItem
    form_class = StockItemForm
    template_name = 'StockItems/create_stockitems.html'  # تأكد من إنشاء هذا القالب
    success_url = reverse_lazy('stockitem_list')  # أو أي مسار آخر تريده بعد الحفظ

    def form_valid(self, form):
        # تعيين initial_balance إلى current_quantity عند الإنشاء
        form.instance.current_quantity = form.instance.initial_balance
        return super().form_valid(form)



# class DeleteStockItem(View):  # view class to delete stock item
#     template_name = "delete_stockitem.html"  # 'delete_stockitem.html' used as the template
#     success_message = "Stock item has been deleted successfully"  # displays message when form is submitted

#     def get(self, request, pk):
#         stock_item = get_object_or_404(StockItem, pk=pk)
#         return render(request, self.template_name, {'stock_item': stock_item})

#     def post(self, request, pk):
#         stock_item = get_object_or_404(StockItem, pk=pk)

#         # الحذف الناعم
#         stock_item.is_deleted = True
#         stock_item.save()
#         messages.success(request, self.success_message)
#         return redirect('stockitem-list')  # تأكد من أن هذا هو المسار الصحيح للعناصر


class CreateCategory(SuccessMessageMixin,CreateView):                                 # createview class to add new stock, mixin used to display message
    model = Category                                                                       # setting 'Stock' model as model
    form_class = CategoryForm                                                              # setting 'StockForm' form as form
    template_name = "categories/create_category.html"                                                   # 'edit_stock.html' used as the template
    success_url = '/stock/category_list'                                                          # redirects to 'inventory' page in the url after submitting the form
    success_message = _("Category has been created successfully")  


class CategoryListView(FilterView):
    filterset_class = CategoryFilter
    queryset = Category.objects.filter(is_deleted=False)
    template_name = 'categories/category_list.html'
    context_object_name = 'categories'
    paginate_by = 10 


class DeleteCategory(View):  # view class to delete category
    template_name = "categories/delete_category.html"  # 'delete_category.html' used as the template
    success_message = _("Category has been deleted successfully")  # displays message when form is submitted

    def get(self, request, pk):
        category = get_object_or_404(Category, pk=pk)
        return render(request, self.template_name, {'category': category})

    def post(self, request, pk):
        category = get_object_or_404(Category, pk=pk)

        # تحقق مما إذا كانت هناك عناصر مرتبطة بالفئة
        if category.items.exists():
            messages.warning(request, _("Cannot delete the category as it has associated items."))
            return redirect('category_list')  # استبدل بالاسم الصحيح للعرض

        # الحذف الناعم
        category.is_deleted = True
        category.save()
        messages.success(request, self.success_message)
        return redirect('category_list')



class CreateStation(SuccessMessageMixin,CreateView):                                 # createview class to add new stock, mixin used to display message
    model = Station                                                                       # setting 'Stock' model as model
    form_class = StationForm                                                              # setting 'StockForm' form as form
    template_name = "stations/create_station.html"                                                   # 'edit_stock.html' used as the template
    success_url = '/stock/station_list'                                                          # redirects to 'inventory' page in the url after submitting the form
    success_message = _("Station has been created successfully")  


class StationListView(FilterView):
    filterset_class = StationFilter
    queryset = Station.objects.filter().order_by('name')  
    template_name = 'stations/station_list.html'
    context_object_name = 'stations'
    paginate_by = 5


class DeleteStation(View):  # view class to delete station
    template_name = "stations/delete_station.html"  # 'delete_station.html' used as the template
    success_message = _("Station has been deleted successfully")  # displays message when form is submitted

    def get(self, request, pk):
        station = get_object_or_404(Station, pk=pk)
        return render(request, self.template_name, {'station': station})

    def post(self, request, pk):
        station = get_object_or_404(Station, pk=pk)

        # تحقق مما إذا كانت هناك عناصر مرتبطة بالمحطة
        if station.items.exists():
            messages.warning(request, _("Cannot delete the station as it has associated items."))
            return redirect('station_list')  # 

        # الحذف الناعم
        station.is_deleted = True
        station.save()
        messages.success(request, self.success_message)
        return redirect('station_list')


class CreateSupplier(SuccessMessageMixin,CreateView):                                
    model = Supplier                                                                       
    form_class = SupplierForm                                                              
    template_name = "suppliers/create_supplier.html"                                                   
    success_url = '/suppliers/supplier_list'                                                          
    # success_url = '/'                                                         
    success_message = _("Suppliers has been created successfully")

class SupplierListView(FilterView):
    filterset_class = SupplierFilter
    queryset = Supplier.objects.filter(is_deleted=False)
    template_name = 'suppliers/supplier_list.html'
    context_object_name = 'suppliers'
    paginate_by = 3

class DeleteSupplier(View):  # view class to delete supplier
    template_name = "suppliers/delete_supplier.html"  # 'delete_supplier.html' used as the template
    success_message = _("Supplier has been deleted successfully")  # displays message when form is submitted

    def get(self, request, pk):
        supplier = get_object_or_404(Supplier, pk=pk)
        return render(request, self.template_name, {'supplier': supplier})

    def post(self, request, pk):
        supplier = get_object_or_404(Supplier, pk=pk)

        # تحقق مما إذا كانت هناك عمليات أو عناصر مرتبطة بالمورد
        if supplier.items.exists():
            messages.warning(request, _("Cannot delete the supplier as it has associated items or operations."))
            return redirect('supplier_list')  
        

        supplier.is_deleted = True
        supplier.save()
        messages.success(request, self.success_message)
        return redirect('supplier_list')

    
class CreateBeneficiar(SuccessMessageMixin,CreateView):                                
    model = Beneficiar                                                                       
    form_class = BeneficiarForm                                                              
    template_name = "beneficiars/create_beneficiar.html"                                                   
    success_url = 'beneficiar-list'                                                          
    # success_url = '/'                                                         
    success_message = _("Beneficiars has been created successfully")

class BeneficiarListView(FilterView):
    filterset_class = BeneficiarFilter
    queryset = Beneficiar.objects.filter(is_deleted=False)
    template_name = 'beneficiars/beneficiar_list.html'
    context_object_name = 'beneficiars'
    paginate_by = 3 


class DeleteBeneficiar(View):  # view class to delete beneficiar
    model = Beneficiar
    template_name = "beneficiars/delete_beneficiar.html"  # 'delete_beneficiar.html' used as the template
    success_message = _("Beneficiar has been deleted successfully")  # displays message when form is submitted

    def get(self, request, pk):
        beneficiar = get_object_or_404(Beneficiar, pk=pk)
        return render(request, self.template_name, {'beneficiar': beneficiar})

    def post(self, request, pk):
        beneficiar = get_object_or_404(Beneficiar, pk=pk)

        # تحقق مما إذا كانت هناك عمليات أو عناصر مرتبطة بالمستفيد
        if beneficiar.items.exists():
            messages.warning(request, _("Cannot delete the beneficiar as it has associated items or operations."))
            return redirect('beneficiar_list')  
        
        beneficiar.is_deleted = True
        beneficiar.save()
        messages.success(request, self.success_message)
        return redirect('beneficiar_list')


from django.shortcuts import render
from transactions.models import *

def dashboard_view(request):
    # جلب إجمالي المخزون
    stock_data = Stock.objects.all()

    # جلب بيانات العمليات الواردة
    incoming_operations = IncomingOperation.objects.order_by('-date')[:5]  # آخر 5 عمليات واردة

    # جلب بيانات العمليات الصادرة
    outgoing_operations = OutgoingOperation.objects.order_by('-date')[:5]  # آخر 5 عمليات صادرة

    context = {
        'stock_data': stock_data,
        'incoming_operations': incoming_operations,
        'outgoing_operations': outgoing_operations,
    }
    return render(request, 'home.html', context)
