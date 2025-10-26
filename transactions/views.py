from django.shortcuts import render, redirect
from .forms import *
from .models import *
from stock.models import *
# from easy_pdf.views import PDFTemplateView
from .filters import *
# from .filters import *
from django_filters.views import FilterView 
# from django.views import generic
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.utils.translation import gettext as _


from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, View

from django.views.generic import DetailView

# Detail View for a single IncomingOperation
class IncomingOperationDetailView(DetailView):
    model = IncomingOperation
    template_name = 'incoperations/incoming_operation_detail.html'
    context_object_name = 'operation'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = IncomingItem.objects.filter(operation=self.object)
        return context


class IncomingOperationListView(FilterView):
    model = IncomingOperation
    filterset_class = IncomingOperationFilter
    template_name = 'incoperations/incoming_list.html'  # Adjust this path to your template location
    context_object_name = 'operations'  # The name used in the template to reference the list
    paginate_by=10


    
# Create View for IncomingOperation


from django.db import transaction
from django.db import transaction
from django.core.exceptions import ValidationError

class IncomingOperationCreateView(View):
    template_name = 'incoperations/create_incoming.html'

    def get(self, request):
        form = IncomingOperationForm()
        formset = IncomingItemFormset()
        # stocks = Stock.objects.all()
        context = {
            'form': form,
            'formset': formset,
            # 'stocks': stocks
        }
        return render(request, self.template_name, context)

    def post(self, request):
        form = IncomingOperationForm(request.POST)
        formset = IncomingItemFormset(request.POST)


        if form.is_valid() and formset.is_valid() and any(item.cleaned_data for item in formset):
            try:
                with transaction.atomic(): 

                    operation_obj = form.save(commit=False)
                    operation_obj.save(        # try:
                     )


                    for item_form in formset:
                        if item_form.cleaned_data:  
                            incoming_item = item_form.save(commit=False)
                            incoming_item.operation = operation_obj
                            incoming_item.save()

                    messages.success(request, _("Incoming operation created successfully."))
                    return redirect('incoming_list')

            except Exception as e:
                # form.add_error(None, _("Error saving operation: ") + str(e))

                form.add_error(None, f"Error saving operation: {e.message}")

        context = {
            'form': form,
            'formset': formset,
            # 'stocks': stocks,
        }
        return render(request, self.template_name, context)



from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
# from django.forms import inlineformset_factory
from .models import IncomingReturnOperation, IncomingReturnedItem
from .forms import IncomingReturnOperationForm, IncomingReturnedItemForm





class IncomingReturnOperationDetailView(DetailView):
    model = IncomingReturnOperation
    template_name = 'incomreturns/incomreturn_detail.html'
    context_object_name = 'return_operation'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Retrieve the returned items related to the specific return operation
        context['returned_items'] = IncomingReturnedItem.objects.filter(return_operation=self.object)
        return context


class IncomingReturnOperationListView(ListView):
    model = IncomingReturnOperation
    template_name = 'incomreturns/incomreturn_list.html'  # Adjust this path to your template location
    context_object_name = 'return_operations'  # The name used in the template to reference the list
    paginate_by=5


class IncomingReturnOperationCreateView(CreateView):
    model = IncomingReturnOperation
    form_class = IncomingReturnOperationForm
    template_name = 'incomreturns/create_incomreturn.html'
    # success_url = reverse_lazy('incomreturn_list')

    def get(self, request):
        incoming_operation = get_object_or_404(IncomingOperation)
        formset = IncomingReturnedItemFormset()
        form = IncomingReturnOperationForm(initial={
            # 'outgoing_operation': outgoing_operation,
            'outgoing_date': incoming_operation.date,
            'stock': incoming_operation.stock,
            # 'beneficiar': incoming_operation.beneficiar,
        })

        context = {
            'form': form,
            'formset': formset,
            'incoming_operation': incoming_operation

        }
        return render(request, self.template_name, context)

    def post(self, request):
        incoming_operation = get_object_or_404(IncomingOperation)
 
        form = IncomingReturnOperationForm(request.POST)
        formset = IncomingReturnedItemFormset(request.POST)

        if form.is_valid() and formset.is_valid() and any(item_form.cleaned_data for item_form in formset):
            try:
                with transaction.atomic():
                    incoming_return_operation = form.save(commit=False)
                    incoming_return_operation.incoming_operation = incoming_operation
                    incoming_return_operation.stock = incoming_operation.stock
                    # incoming_return_operation.beneficiar = incoming_operation.beneficiar  # تأكد من ضبط هذا الحقل
                    # incoming_return_operation.outgoing_date = incoming_operation.date
                    incoming_return_operation.save()

                    for item_form in formset:
                        if item_form.cleaned_data:  
                            incoming_returned_item = item_form.save(commit=False)
                            incoming_returned_item.incoming_return_operation = incoming_return_operation
                            incoming_returned_item.save()

                    messages.success(request, "Incoming Return operation created successfully.")

            except Exception as a:
                form.add_error(None, f"Error saving operation: {a}")

        # else:
        #     if not any(item_form.cleaned_data for item_form in formset):
        #         messages.error(request, "At least one item is required for the outgoing return operation.")
        context = {
            'form': form,
            'formset': formset,
            'incoming_operation': incoming_operation
        }
        return render(request, self.template_name, context)
    

# class IncomingReturnOperationCreateView(CreateView):
#     model = IncomingReturnOperation
#     form_class = IncomingReturnOperationForm
#     template_name = 'incomreturns/create_incomreturn.html'
#     success_url = reverse_lazy('incomreturn_list')

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         # Create an inline formset for IncomingReturnedItem related to IncomingReturnOperation
#         ReturnedItemFormSet = inlineformset_factory(IncomingReturnOperation, IncomingReturnedItem, 
#         form=IncomingReturnedItemForm, extra=1, can_delete=False)
        
#         # Pass formset to context
#         if self.request.POST:
#             context['formset'] = ReturnedItemFormSet(self.request.POST)
#         else:
#             context['formset'] = ReturnedItemFormSet()
#         return context

#     def form_valid(self, form):
#         context = self.get_context_data()
#         formset = context['formset']
#         if form.is_valid() and formset.is_valid():
            
#             # Save the main IncomingReturnOperation form
#             self.object = form.save()
#             # Link and save each item in the formset
#             formset.instance = self.object
#             formset.save()
#             return redirect(self.success_url)
#         else:
#             return self.form_invalid(form)



class OutgoingOperationListView(FilterView):
    filterset_class = OutgoingOperationFilter
    model = OutgoingOperation
    template_name = 'outoperations/outgoing_list.html'  # Adjust this path to your template location
    context_object_name = 'operations'  # The name used in the template to reference the list
    paginate_by=10

    def get_queryset(self):
        # Custom query logic if needed, e.g., filtering or ordering
        return OutgoingOperation.objects.all().order_by('-date')
    


from django.forms import inlineformset_factory
from django.contrib import messages
from .models import OutgoingOperation, OutgoingItem, Stock
from .forms import OutgoingOperationForm, OutgoingItemForm
from django.db import transaction
from django.shortcuts import render, redirect
from django.views import View
from django.contrib import messages
from .models import OutgoingOperation, OutgoingItem, Stock
from .forms import OutgoingOperationForm, OutgoingItemFormset

class OutgoingOperationCreateView(View):
    template_name = 'outoperations/create_outgoing.html'

    def get(self, request):
        form = OutgoingOperationForm()
        formset = OutgoingItemFormset()
        # form.fields['stock'].queryset = Stock.objects.filter(is_deleted=False)  # تخصيص الحقل هنا
        # form.fields['beneficiar'].queryset = Beneficiar.objects.filter(is_deleted=False)  # تخصيص الحقل هنا

        context = {
            'form': form,
            'formset': formset,
            # 'stocks': Stock.objects.filter(is_deleted=False)  # إذا كنت تعرض المخازن في مكان آخر
            # 'beneficiars': beneficiars
        }
        return render(request, self.template_name, context)

    def post(self, request):
        form = OutgoingOperationForm(request.POST)
        formset = OutgoingItemFormset(request.POST)

        if form.is_valid() and formset.is_valid() and any(item.cleaned_data for item in formset):
            try:
                with transaction.atomic(): 

                    operation_obj = form.save(commit=False)
                    operation_obj.save()


                    for item_form in formset:
                        if item_form.cleaned_data:
                            outgoing_item = item_form.save(commit=False)
                            outgoing_item.operation = operation_obj
                            outgoing_item.save()

                    messages.success(request, _("Outgoing operation created successfully."))
                    return redirect('outgoing-list')
            except Exception as e:
              
                form.add_error(None, _("Error saving operation: ") + str(e))

                # form.add_error(None, f"Error saving operation: {e}")
        

        stocks = Stock.objects.all()
        context = {
            'form': form,
            'formset': formset,
            'stocks': stocks,

        }
        return render(request, self.template_name, context)


from django.views.generic import DeleteView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin

class OutgoingOperationDeleteView(SuccessMessageMixin, DeleteView):
    model = OutgoingOperation
    template_name = "outoperations/delete_outgoing.html"
    success_url = reverse_lazy('outgoing-list')

    def delete(self, *args, **kwargs):
        self.object = self.get_object()
        items = OutgoingItem.objects.filter(operation=self.object)
        for item in items:
            stock_item = get_object_or_404(StockItem, stock=self.object.stock, category=item.category)
            stock_item.current_quantity += item.quantity
            stock_item.save()
        messages.success(self.request, "Outgoing operation has been deleted successfully")
        return super().delete(*args, **kwargs)


class OutgoingReturnOperationListView(ListView):
    model = OutgoingReturnOperation
    template_name = 'outgoingreturns/outgoingreturn_list.html'  # Adjust this path to your template location
    context_object_name = 'return_operations'  # The name used in the template to reference the list
    paginate_by=10

# class OutgoingReturnOperationCreateView(View):
#     model = OutgoingReturnOperation
#     form_class = OutgoingReturnOperationForm
#     template_name = 'outgoingreturns/create_outgoingreturn.html'

#     def get(self, request):
#         operation_form = OutgoingReturnOperationForm()
#         ReturnedItemFormSet = modelformset_factory(OutgoingReturnedItem, form=OutgoingReturnedItemForm, extra=1)
#         item_formset = ReturnedItemFormSet(queryset=OutgoingReturnedItem.objects.none())
        
#         return render(request, self.template_name, {
#             'operation_form': operation_form,
#             'item_formset': item_formset
#         })

#     def post(self, request):
#         operation_form = OutgoingReturnOperationForm(request.POST)
#         ReturnedItemFormSet = modelformset_factory(OutgoingReturnedItem, form=OutgoingReturnedItemForm, extra=1)
#         item_formset = ReturnedItemFormSet(request.POST, queryset=OutgoingReturnedItem.objects.none())

#         if operation_form.is_valid() and item_formset.is_valid():
#             try:
#                 with transaction.atomic():
#                     # حفظ عملية الإرجاع
#                     outgoing_return_operation = operation_form.save()

#                     # ربط `outgoing_return_operation` لكل عنصر مرتجع
#                     for form in item_formset:
#                         if form.cleaned_data:  # التحقق من وجود بيانات صالحة في الفورم
#                             outgoing_returned_item = form.save(commit=False)
#                             outgoing_returned_item.outgoing_return_operation = outgoing_return_operation
#                             outgoing_returned_item.save()

#                     return redirect('outgoingreturn_list')  # إعادة التوجيه إلى قائمة العمليات
#             except ValidationError as e:
#                 operation_form.add_error(None, e)
        
#         return render(request, self.template_name, {
#             'operation_form': operation_form,
#             'item_formset': item_formset
#         })

class OutgoingReturnOperationCreateView(View):
    template_name = 'outgoingreturns/create_outgoingreturn.html'

    def get(self, request, outgoing_operation_id):
        outgoing_operation = get_object_or_404(OutgoingOperation, id=outgoing_operation_id)
        formset = OutgoingReturnedItemFormSet()
        form = OutgoingReturnOperationForm(initial={
            'outgoing_operation': outgoing_operation,
            'outgoing_date': outgoing_operation.date,
            'stock': outgoing_operation.stock,
            'beneficiar': outgoing_operation.beneficiar,
        })

        context = {
            'form': form,
            'formset': formset,
            'outgoing_operation': outgoing_operation

        }
        return render(request, self.template_name, context)

    def post(self, request, outgoing_operation_id):
        outgoing_operation = get_object_or_404(OutgoingOperation, id=outgoing_operation_id)
 
        form = OutgoingReturnOperationForm(request.POST)
        formset = OutgoingReturnedItemFormSet(request.POST)


        if form.is_valid() and formset.is_valid() and any(item_form.cleaned_data for item_form in formset):
            try:
                with transaction.atomic():
                    outgoing_return_operation = form.save(commit=False)
                    outgoing_return_operation.outgoing_operation = outgoing_operation
                    # outgoing_return_operation.stock = outgoing_operation.stock
                    # outgoing_return_operation.beneficiar = outgoing_operation.beneficiar  # تأكد من ضبط هذا الحقل
                    # outgoing_return_operation.outgoing_date = outgoing_operation.date
                    outgoing_return_operation.save()

                    for item_form in formset:
                        if item_form.cleaned_data:  
                            outgoing_returned_item = item_form.save(commit=False)
                            outgoing_returned_item.outgoing_return_operation = outgoing_return_operation
                            outgoing_returned_item.save()

                    messages.success(request, "Outgoing Return operation created successfully.")
                    return redirect('outgoingreturn_list')

            except Exception as a:
                form.add_error(None, f"Error saving operation: {a}")

        # else:
        #     if not any(item_form.cleaned_data for item_form in formset):
        #         messages.error(request, "At least one item is required for the outgoing return operation.")
        context = {
            'form': form,
            'formset': formset,
            'outgoing_operation': outgoing_operation
        }
        return render(request, self.template_name, context)
    
# from django.shortcuts import get_object_or_404, redirect
# from django.views import View
# from django.contrib import messages
# from django.db import transaction
# from django.shortcuts import get_object_or_404, redirect
# from django.views import View
# from django.contrib import messages
# from django.db import transaction
# # from .forms import OutgoingReturnOperationForm, OutgoingReturnedItemFormset
# from .models import OutgoingOperation, OutgoingReturnOperation





# from django.views.generic.edit import CreateView
# from django.core.exceptions import ValidationError
# from django.shortcuts import redirect
# from django.urls import reverse_lazy
# from .models import DamageOperation
# from .forms import DamageOperationForm

class DamageOperationCreateView(CreateView):
    model = DamageOperation
    form_class = DamageOperationForm
    template_name = 'damage_operation/create_damage_operation.html'  # Adjust the path as per your template structure
    success_url = reverse_lazy('damage_operation_list')  # Adjust the URL name as per your URLs

    def form_valid(self, form):
        """
        This method is called when the form is valid. It tries to save the form
        and handle any custom validation errors raised by the model.
        """
        try:
            # Try to save the form (will trigger the model's clean method)
            form.save()
            return super().form_valid(form)
        except ValidationError as e:
            # If a ValidationError occurs, add it to the form's non_field_errors
            form.add_error(None, e)
            return self.form_invalid(form)

    def form_invalid(self, form):
        """
        If the form is invalid, re-render the page with validation errors.
        """
        return super().form_invalid(form)

# views.py

from django.shortcuts import render, redirect
from django.db.models import Sum
from .models import IncomingOperation, OutgoingOperation,  DamageOperation
from .forms import StockReportForm
from django.views import View
from django_filters.views import FilterView 

from django.shortcuts import render
from django.db.models import Sum
from .forms import StockReportForm
from .models import IncomingOperation, OutgoingOperation

# class StockMovementReportView(View):
#     # filterset_class = StockFilter
#     # queryset = Stock.objects.filter(is_deleted=False)
#     template_name = 'reports/stock_movement_report.html'
#     # context_object_name = 'incoming_operations'
#     paginate_by = 5    


#     def get(self, request):
#         form = StockReportForm()
#         return render(request, self.template_name, {'form': form})

#     def post(self, request):
#         form = StockReportForm(request.POST)
#         if form.is_valid():
#             stock = form.cleaned_data['stock']
#             stock_id = stock.id

#             
#             incoming_operations = IncomingOperation.objects.filter(stock_id=stock_id)
#             outgoing_operations = OutgoingOperation.objects.filter(stock_id=stock_id)
#             # return_operations = ReturnOperation.objects.filter(stock_id=stock_id)
#             # damage_operations = DamageOperation.objects.filter(stock_id=stock_id)

#             
#             incoming_total = incoming_operations.aggregate(total_quantity=Sum('incomingitem__quantity'))['total_quantity'] or 0
#             outgoing_total = outgoing_operations.aggregate(total_quantity=Sum('outgoingitem__quantity'))['total_quantity'] or 0
#             # return_total = return_operations.aggregate(total_quantity=Sum('returnitem__quantity'))['total_quantity'] or 0
#             # damage_total = damage_operations.aggregate(total_quantity=Sum('damageitem__quantity'))['total_quantity'] or 0

#             
#             context = {
#                 'form': form,
#                 'selected_stock': stock,
#                 'incoming_operations': incoming_operations,
#                 'outgoing_operations': outgoing_operations,
#                 # 'return_operations': return_operations,
#                 # 'damage_operations': damage_operations,
#                 'incoming_total': incoming_total,
#                 'outgoing_total': outgoing_total,
#                 # 'return_total': return_total,
#                 # 'damage_total': damage_total,
#             }
#             return render(request, self.template_name, context)

#         
#         return render(request, self.template_name, {'form': form})


# from django.core.paginator import Paginator
# from django.db.models import Sum
# from django.shortcuts import render
# from django.views import View
# from .models import IncomingOperation, OutgoingOperation

from django.core.paginator import Paginator
from django.db.models import Sum
from django.utils import timezone
from django.views import View
from django.shortcuts import render
from .forms import StockReportForm
from .models import IncomingOperation, OutgoingOperation, Stock

# class HelloPDFView(PDFTemplateView):
#     template_name = 'reports/stock_movement_report.html'

# class StockMovementReportView(View):
#     template_name = 'reports/stock_movement_report.html'
#     paginate_by = 5  # عدد العمليات لكل صفحة

#     def get(self, request):
#         form = StockReportForm()
#         return render(request, self.template_name, {'form': form})

#     def post(self, request):
#         form = StockReportForm(request.POST)
#         if form.is_valid():
#             stock = form.cleaned_data['stock']
#             start_date = form.cleaned_data.get('start_date', timezone.now().date())
#             end_date = form.cleaned_data.get('end_date', timezone.now().date())

#             # فلترة العمليات حسب المخزن والتاريخ
#             incoming_operations = IncomingOperation.objects.filter(
#                 stock=stock,
#                 date__range=[start_date, end_date]
#             )
#             outgoing_operations = OutgoingOperation.objects.filter(
#                 stock=stock,
#                 date__range=[start_date, end_date]
#             )

#             # حساب إجمالي الكميات لكل نوع من العمليات
#             incoming_total = incoming_operations.aggregate(total_quantity=Sum('incomingitem__quantity'))['total_quantity'] or 0
#             outgoing_total = outgoing_operations.aggregate(total_quantity=Sum('outgoingitem__quantity'))['total_quantity'] or 0

#             # إعداد Paginator
#             # all_operations = incoming_operations & outgoing_operations
#             # paginator = Paginator(all_operations, self.paginate_by)
#             # page_number = request.GET.get('page')
#             # page_obj = paginator.get_page(page_number)

#             context = {
#                 'form': form,   
#                 'selected_stock': stock,
#                 # 'page_obj': page_obj,
#                 'incoming_operations': incoming_operations,
#                 'outgoing_operations': outgoing_operations,
#                 'incoming_total': incoming_total,
#                 'outgoing_total': outgoing_total,

#                 'start_date': start_date,
#                 'end_date': end_date,
#             }
#             return render(request, self.template_name, context)

#         return render(request, self.template_name, {'form': form})
    
# معا التصدير بي دف  الاول ساااابر


# from django.http import HttpResponse
# from django.template.loader import render_to_string
# from weasyprint import HTML
from django.utils import timezone
from django.db.models import Sum
from .forms import StockReportForm
from .models import IncomingOperation, OutgoingOperation

from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.utils import timezone
from django.db.models import Sum
from .forms import StockReportForm
from .models import Stock, IncomingOperation, OutgoingOperation

class StockMovementReportView(View):
    template_name = 'reports/stock_movement_report.html'
    paginate_by = 5  # عدد العمليات لكل صفحة

    def get(self, request):
        form = StockReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = StockReportForm(request.POST)
        if form.is_valid():
            stock = form.cleaned_data['stock']
            start_date = form.cleaned_data.get('start_date', timezone.now().date())
            end_date = form.cleaned_data.get('end_date', timezone.now().date())

            # فلترة العمليات حسب المخزن والتاريخ
            incoming_operations = IncomingOperation.objects.filter(
                stock=stock,
                date__range=[start_date, end_date]
            )
            outgoing_operations = OutgoingOperation.objects.filter(
                stock=stock,
                date__range=[start_date, end_date]
            )

            # حساب إجمالي الكميات لكل نوع من العمليات
            incoming_total = incoming_operations.aggregate(total_quantity=Sum('incomingitem__quantity'))['total_quantity'] or 0
            outgoing_total = outgoing_operations.aggregate(total_quantity=Sum('outgoingitem__quantity'))['total_quantity'] or 0

            # تحقق مما إذا كان المستخدم طلب PDF
            if 'export_pdf' in request.POST:
                return self.generate_pdf(stock, start_date, end_date, incoming_operations, outgoing_operations, incoming_total, outgoing_total)

            context = {
                'form': form,   
                'selected_stock': stock,
                'incoming_operations': incoming_operations,
                'outgoing_operations': outgoing_operations,
                'incoming_total': incoming_total,
                'outgoing_total': outgoing_total,
                'start_date': start_date,
                'end_date': end_date,
            }
            return render(request, self.template_name, context)

        return render(request, self.template_name, {'form': form})

    def generate_pdf(self, stock, start_date, end_date, incoming_operations, outgoing_operations, incoming_total, outgoing_total):
        # إعداد استجابة HTTP لـ PDF
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="stock_movement_report_{stock.name}.pdf"'

        # إنشاء كائن Canvas من ReportLab
        pdf = canvas.Canvas(response, pagesize=A4)
        width, height = A4

        # كتابة العنوان
        pdf.setFont("Helvetica-Bold", 16)
        pdf.drawString(200, height - 50, "Stock Movement Report")
        
        # معلومات المخزون والتواريخ
        pdf.setFont("Helvetica", 12)
        pdf.drawString(50, height - 100, f"Stock: {stock.name}")
        pdf.drawString(50, height - 120, f"Date Range: {start_date} to {end_date}")

        # عرض البيانات للعمليات الواردة
        pdf.drawString(50, height - 150, "Incoming Operations:")
        y_position = height - 180
        pdf.setFont("Helvetica", 10)
        for operation in incoming_operations:
            pdf.drawString(60, y_position, f"Date: {operation.date}, Quantity: {operation.incomingitem_set.aggregate(Sum('quantity'))['quantity__sum']}")
            y_position -= 20

        # عرض البيانات للعمليات الصادرة
        pdf.setFont("Helvetica", 12)
        pdf.drawString(50, y_position - 20, "Outgoing Operations:")
        y_position -= 50
        pdf.setFont("Helvetica", 10)
        for operation in outgoing_operations:
            pdf.drawString(60, y_position, f"Date: {operation.date}, Quantity: {operation.outgoingitem_set.aggregate(Sum('quantity'))['quantity__sum']}")
            y_position -= 20

        # عرض الإجماليات
        pdf.setFont("Helvetica-Bold", 12)
        pdf.drawString(50, y_position - 30, f"Total Incoming: {incoming_total}")
        pdf.drawString(50, y_position - 50, f"Total Outgoing: {outgoing_total}")

        # إنهاء وإنشاء PDF
        pdf.showPage()
        pdf.save()
        return response



from django.views import View
from django.shortcuts import render
from .forms import StockReportForm  # يفترض أن هذا النموذج يتضمن حقل اختيار للمخزن
from .models import StockItem, Stock

class StockStatusReportView(View):
    template_name = 'reports/stock_status_report.html'

    def get(self, request):
        form = StockReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = StockReportForm(request.POST)
        if form.is_valid():
            stock = form.cleaned_data['stock']
            start_date = form.cleaned_data.get('start_date', timezone.now().date())
            end_date = form.cleaned_data.get('end_date', timezone.now().date())
            # استرجاع الأصناف المرتبطة بالمخزن
            stock_items = StockItem.objects.filter(
            stock=stock,
            )

            context = {
                'form': form,
                'selected_stock': stock,
                'stock_items': stock_items,

                'start_date': start_date,
                'end_date': end_date,
            }
            return render(request, self.template_name, context)
        
        return render(request, self.template_name, {'form': form})


from django.views import View
from django.shortcuts import render
from django.db.models import Sum
from .forms import CategoryReportForm  # يفترض أن هذا النموذج يحتوي على حقل اختيار للصنف

class CategoryMovementReportView(View):
    template_name = 'reports/category_movement_report.html'

    def get(self, request):
        form = CategoryReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = CategoryReportForm(request.POST)
        if form.is_valid():
            category = form.cleaned_data['category']
            
            # جلب العمليات المرتبطة بالصنف
            incoming_operations = IncomingOperation.objects.filter(incomingitem__category=category)
            outgoing_operations = OutgoingOperation.objects.filter(outgoingitem__category=category)
            # return_operations = ReturnOperation.objects.filter(returnitem__category=category)
            # damage_operations = DamageOperation.objects.filter(damageitem__category=category)
            
            # حساب إجمالي الكميات لكل عملية
            incoming_total = incoming_operations.aggregate(total_quantity=Sum('incomingitem__quantity'))['total_quantity'] or 0
            outgoing_total = outgoing_operations.aggregate(total_quantity=Sum('outgoingitem__quantity'))['total_quantity'] or 0
            # return_total = return_operations.aggregate(total_quantity=Sum('returnitem__quantity'))['total_quantity'] or 0
            # damage_total = damage_operations.aggregate(total_quantity=Sum('damageitem__quantity'))['total_quantity'] or 0

            context = {
                'form': form,
                'selected_category': category,
                'incoming_operations': incoming_operations,
                'outgoing_operations': outgoing_operations,
                # 'return_operations': return_operations,
                # 'damage_operations': damage_operations,
                'incoming_total': incoming_total,
                'outgoing_total': outgoing_total,
                # 'return_total': return_total,
                # 'damage_total': damage_total,
            }
            return render(request, self.template_name, context)

        return render(request, self.template_name, {'form': form})


from django.views import View
from django.shortcuts import render
from .forms import CategoryReportForm  # يفترض أن هذا النموذج يحتوي على حقل اختيار للصنف
from .models import StockItem, Category

class CategoryStockReportView(View):
    template_name = 'reports/categorystatus_stock_report.html'

    def get(self, request):
        form = CategoryReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = CategoryReportForm(request.POST)
        if form.is_valid():
            category = form.cleaned_data['category']
            
            # جلب العناصر المرتبطة بالصنف في جميع المخازن
            stock_items = StockItem.objects.filter(category=category)

            # إعداد السياق لعرض البيانات
            context = {
                'form': form,
                'selected_category': category,
                'stock_items': stock_items,
            }
            return render(request, self.template_name, context)

        return render(request, self.template_name, {'form': form})
    
# 5
from django.views import View
from django.shortcuts import render
from .forms import BeneficiaryReportForm  # يفترض أن هذا النموذج يحتوي على حقل اختيار للمستفيد
from .models import OutgoingOperation

class OutgoingOperationsByBeneficiarReportView(View):
    template_name = 'reports/outgoing_bybeneficiary_report.html'

    def get(self, request):
        form = BeneficiaryReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = BeneficiaryReportForm(request.POST)
        if form.is_valid():
            beneficiar = form.cleaned_data['beneficiar']
            
            # جلب عمليات الصادر المرتبطة بالمستفيد المحدد
            outgoing_operations = OutgoingOperation.objects.filter(beneficiar=beneficiar)

            # إعداد السياق لعرض البيانات
            context = {
                'form': form,
                'selected_beneficiary': beneficiar,
                'outgoing_operations': outgoing_operations,
            }
            return render(request, self.template_name, context)

        return render(request, self.template_name, {'form': form})

#  report 6

from django.views import View
from django.shortcuts import render
from django.db.models import Sum
from .models import IncomingOperation
from .forms import IncomingReportForm

class IncomingOperationReportView(View):
    template_name = 'reports/incomingbysupplier_or_station_report.html'

    def get(self, request):
        form = IncomingReportForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = IncomingReportForm(request.POST)
        if form.is_valid():
            supplier = form.cleaned_data['supplier']
            station = form.cleaned_data['station']
            
            
            if supplier:
                incoming_operations = IncomingOperation.objects.filter(supplier=supplier)
                selected_supplier = supplier
                selected_station = None
            elif station:
                incoming_operations = IncomingOperation.objects.filter(station=station)
                selected_station = station
                selected_supplier = None
            
           
            incoming_total = incoming_operations.aggregate(total_quantity=Sum('incomingitem__quantity'))['total_quantity'] or 0

            context = {
                'form': form,
                'selected_supplier': selected_supplier,
                'selected_station': selected_station,
                'incoming_operations': incoming_operations,
                'incoming_total': incoming_total,
            }
            return render(request, self.template_name, context)

        return render(request, self.template_name, {'form': form})


# # Damage operation

# Create View for DamageOperation along with DamagedItems
# class DamageOperationCreateView(CreateView):
#     model = DamageOperation
#     form_class = DamageOperationForm
#     template_name = 'damage_operation/create_damage_operation.html'
#     success_url = reverse_lazy('damage_operation_list')

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     if self.request.POST:
    #         context['formset'] = DamagedItemFormSet(self.request.POST)
    #     else:
    #         context['formset'] = DamagedItemFormSet()
    #     context['title'] = 'Create New Damage Operation'
    #     return context

#     def form_valid(self, form):
#         context = self.get_context_data()
#         formset = context['formset']
#         if form.is_valid() and formset.is_valid():
#             self.object = form.save()  # Save the main form (DamageOperation)
#             formset.instance = self.object  # Set the parent instance in the formset
#             formset.save()  # Save the formset (DamagedItem)
#             return redirect(self.success_url)
#         else:
#             return self.form_invalid(form)


# Update View for Damage Operation and Damaged Items
class DamageOperationUpdateView(UpdateView):
    model = DamageOperation
    form_class = DamageOperationForm
    template_name = 'damage_operation/update_damage_operation.html'
    success_url = reverse_lazy('damage_operation_list')

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         if self.request.POST:
#             context['formset'] = DamagedItemFormSet(self.request.POST, instance=self.object)
#         else:
#             context['formset'] = DamagedItemFormSet(instance=self.object)
#         context['title'] = 'Update Damage Operation'
#         return context

#     def form_valid(self, form):
#         context = self.get_context_data()
#         formset = context['formset']
#         if form.is_valid() and formset.is_valid():
#             self.object = form.save()
#             formset.instance = self.object
#             formset.save()
#             return redirect(self.success_url)
#         else:
#             return self.form_invalid(form)

class DamageOperationDetailView(DetailView):
    model = DamageOperation
    template_name = 'damage_operation/damage_operation_detail.html'
    context_object_name = 'damage'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['damage_items'] = DamagedItem.objects.filter(damage_operation=self.object)
        return context


# List View for DamageOperation
class DamageOperationListView(ListView):
    model = DamageOperation
    template_name = 'damage_operation/damage_operation_list.html'
    context_object_name = 'damage_operations'
    paginate_by=5



class DamageOperationCreateView(CreateView):
    template_name = 'damage_operation/create_damage_operation.html'
    # success_url = reverse_lazy('transfer_operation_list')

    def get(self, request):
        form = DamageOperationForm()
        formset = DamagedItemFormset()
        # stocks = Stock.objects.all()
        context = {
            'form': form,
            'formset': formset,
            # 'stocks': stocks
        }
        return render(request, self.template_name, context)

    def post(self, request):
        form = DamageOperationForm(request.POST)
        formset = DamagedItemFormset(request.POST)

        if form.is_valid() and formset.is_valid() and any(item.cleaned_data for item in formset):
            try:
                with transaction.atomic():  
                    
                    operation_obj = form.save(commit=False)
                    operation_obj.save(        # try:
                     )

                   
                    for item_form in formset:
                        if item_form.cleaned_data: 
                            damage_item = item_form.save(commit=False)
                            damage_item.damage_operation = operation_obj
                            damage_item.save()

                    messages.success(request, "Damaged operation created successfully.")
                    return redirect('damage_operation_list')

            except Exception as e:
                
                form.add_error(None, f"Error saving operation: {e}")

        context = {
            'form': form,
            'formset': formset,
        }
        return render(request, self.template_name, context)





from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView
from .models import StockTransferOperation



class StockTransferOperationCreateView(CreateView):
    template_name = 'stock_transfer/create_stock_transfer_operation.html'
    # success_url = reverse_lazy('transfer_operation_list')

    def get(self, request):
        form = StockTransferOperationForm()
        formset = TransferredItemFormset()
        # stocks = Stock.objects.all()
        context = {
            'form': form,
            'formset': formset,
            # 'stocks': stocks
        }
        return render(request, self.template_name, context)

    def post(self, request):
        form = StockTransferOperationForm(request.POST)
        formset = TransferredItemFormset(request.POST)

        if form.is_valid() and formset.is_valid() and any(item.cleaned_data for item in formset):
            try:
                with transaction.atomic():  
                    
                    operation_obj = form.save(commit=False)
                    operation_obj.save(        # try:
                     )

                   
                    for item_form in formset:
                        if item_form.cleaned_data: 
                            transferred_item = item_form.save(commit=False)
                            transferred_item.transfer_operation = operation_obj
                            transferred_item.save()

                    messages.success(request, "Transferred operation created successfully.")
                    return redirect('transfer_operation_list')

            except Exception as e:
                
                form.add_error(None, f"Error saving operation: {e}")

        context = {
            'form': form,
            'formset': formset,
        }
        return render(request, self.template_name, context)


class StockTransferOperationListView(ListView):
    model = StockTransferOperation
    template_name = 'stock_transfer/transfer_operation_list.html'
    context_object_name = 'transfer_operation'
    paginate_by=3

    
    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
        
    #     # Get all Stock Transfer Operations
    #     # transfer_operation = StockTransferOperation.objects.all()
    #     # items = TransferredItem.objects.all()

    #     # Prepare data structure that associates each operation with its transferred items
    #     transfer_data = []
    #     # for operation in transfer_operation:
    #     #     items = TransferredItem.objects.filter(transfer_operation=operation)
    #     #     transfer_data.append({
    #     #         'operation': operation,
    #     #         'items': items
    #     #     })

    #     # Add to context
    #     context['transfer_data'] = transfer_data
    #     context['title'] = 'Stock Transfer Operations List'
    #     return context

from django.utils.translation import get_language

def is_rtl_language():
    return get_language() == 'ar'  # 'ar' هو رمز اللغة العربية

class SomeView(View):
    def get(self, request):
        # التحقق من اللغة
        if is_rtl_language():
            # إرسال متغير لتحديد أن اللغة RTL
            return render(request, '/home.html', {'is_rtl': True})
        else:
            return render(request, '/home.html', {'is_rtl': False})
