from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError


import uuid

# Create your models here.
class Stock(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(unique=True, max_length=100)
    stocker_name = models.CharField(max_length=250)
    phone_number = models.CharField(max_length=9, default='')
    is_deleted = models.BooleanField(default=False)
    # is_frozen = models.BooleanField(default=False)  # 
    date = models.DateTimeField(auto_now_add=True, blank=True, null=True)

    def __str__(self):
        return self.name
  
    
class Category(models.Model):

    name = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)


    class Meta:
        verbose_name = _("Category")
        verbose_name_plural = _("Categories")

    def __str__(self):
        return self.name 
    
class StockItem(models.Model):
    stock = models.ForeignKey(Stock, on_delete=models.PROTECT, related_name='items')  # تعديل العلاقة
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='items')
    unit_of_measurement = models.CharField(max_length=50)
    initial_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    current_quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_deleted = models.BooleanField(default=False)  # إضافة خاصية الحذف الناعم

    def __str__(self):
        return f'{self.category.name} in {self.stock.name}'

    def clean(self):
        # Ensure that both stock and category are saved instances
        if not self.stock.pk or not self.category.pk:
            raise ValidationError('Both stock and category must be saved before validation.')

        # Custom validation: Check if the category already exists for the stock (only for new instances)
        if self.pk is None and StockItem.objects.filter(stock=self.stock, category=self.category).exists():
            raise ValidationError(f'The category "{self.category.name}" already exists for the stock "{self.stock.name}".')

    def save(self, *args, **kwargs):
        # Run validation before saving
        self.clean()
        super(StockItem, self).save(*args, **kwargs)



class Station(models.Model):
    name = models.CharField(max_length=100,null=True)
    address = models.TextField(null=True)
    date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)


    def __str__(self):
        return self.name 

class Supplier(models.Model):
    full_name = models.CharField(max_length=100,null=True)
    phone_number = models.CharField(max_length=15,null=True)
    date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    
    def __str__(self):
        return self.full_name 
        

class Beneficiar(models.Model):
    full_name = models.CharField(max_length=100,null=True)
    phone_number = models.CharField(max_length=15,null=True)
    date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name

