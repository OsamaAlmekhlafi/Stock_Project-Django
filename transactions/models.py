from django.db import models
from stock.models import *
from django.utils.translation import gettext_lazy as _
from decimal import Decimal
from django.utils import timezone
from django.core.exceptions import ValidationError



# # Create your models here.


class IncomingOperation(models.Model):
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    date = models.DateField()
    paper_number = models.CharField(max_length=100)
    supplier = models.ForeignKey(Supplier, on_delete=models.PROTECT, related_name='items')
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='items')
    supply_order_number = models.CharField(max_length=100)
    deliverer_name = models.CharField(max_length=100)
    deliverer_id_number = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    receiver_id_number = models.CharField(max_length=100)
    statement = models.TextField()
    # categories = models.ManyToManyField(Category, through='IncomingItem')

    def __str__(self):

        return f'Incoming  {self.stock.name} - {self.date}'
    

class IncomingItem(models.Model):
    operation = models.ForeignKey(IncomingOperation, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    notes = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        try:
            # البحث عن العنصر في المخزون
            stock_item = StockItem.objects.get(stock=self.operation.stock, category=self.category)
        except StockItem.DoesNotExist:
            raise ValidationError("The category does not exist in the current stock.")


        stock_item.current_quantity += self.quantity  # إضافة الكمية الواردة
        stock_item.save()


        super().save(*args, **kwargs)

        # def save(self, *args, **kwargs):
        #     # Automatically update stock quantity
        # stock_item = StockItem.objects.get(stock=self.operation.stock, category=self.category)
        # stock_item.current_quantity += self.quantity
        # stock_item.save()
        # super().save(*args, **kwargs)
    
class OutgoingOperation(models.Model):
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)
    date = models.DateField()
    paper_number = models.CharField(max_length=100)
    beneficiar = models.ForeignKey(Beneficiar, on_delete=models.CASCADE, related_name='items')
    deliverer_name = models.CharField(max_length=100)
    deliverer_id_number = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    receiver_id_number = models.CharField(max_length=100)
    statement = models.TextField()

    def __str__(self):
    
        return f'Outgoing {self.stock.name} - {self.date}'


class OutgoingItem(models.Model):
    operation = models.ForeignKey(OutgoingOperation, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    transfer_date = models.DateField(blank=True, null=True)
    actual_transfer_date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # try:

        stock_item = StockItem.objects.get(stock=self.operation.stock, category=self.category)
        # if not stock_item:
        #     raise ValidationError("The category does not match any item in the original .")


        if stock_item.current_quantity >= self.quantity:
            stock_item.current_quantity -= self.quantity
            stock_item.save()
        else:
            raise ValidationError (_("Insufficient stock."))

    # except StockItem.DoesNotExist:

    #     raise ValidationError("Stock item for the selected category does not exist.")


        super().save(*args, **kwargs)


    # def clean(self):

    #     try:
    #         stock_item = StockItem.objects.get(stock=self.operation.stock, category=self.category)
    #         if stock_item.current_quantity < self.quantity:
    #             raise ValidationError("Insufficient stock for the selected category.")
    #     except StockItem.DoesNotExist:
    #         raise ValidationError("Stock item for the selected category does not exist.")

    # def save(self, *args, **kwargs):

    #     self.clean()  
    #     stock_item = StockItem.objects.get(stock=self.operation.stock, category=self.category)
    #     stock_item.current_quantity -= self.quantity
    #     stock_item.save()
    #     super().save(*args, **kwargs)

class IncomingReturnOperation(models.Model):
    incoming_operation = models.ForeignKey(IncomingOperation, on_delete=models.CASCADE)
    return_date = models.DateField()
    incoming_date = models.DateTimeField(null=False, editable=False)
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, editable=False)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, editable=False)
    station = models.ForeignKey(Station, on_delete=models.CASCADE, editable=False)
    paper_number = models.CharField(max_length=100)
    deliverer_name = models.CharField(max_length=100)
    deliverer_id_number = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    receiver_id_number = models.CharField(max_length=100)
    statement = models.TextField() 


    def __str__(self):
        return f'Return from {self.incoming_operation} on {self.return_date}'
    
    # def clean(self):
    #         # Check if a return operation already exists for this outgoing operation
    #     if IncomingReturnOperation.objects.filter(incoming_operation=self.incoming_operation).exists():
    #         raise ValidationError(f"A return operation for the incoming operation '{self.incoming_operation}' already exists.")


    def save(self, *args, **kwargs):
        self.clean()
        if self.incoming_operation:
                self.incoming_date = self.incoming_operation.date
                self.stock = self.incoming_operation.stock
                self.supplier = self.incoming_operation.supplier
                self.station = self.incoming_operation.station
        super().save(*args, **kwargs)


class IncomingReturnedItem(models.Model):
    incoming_return_operation = models.ForeignKey(IncomingReturnOperation, on_delete=models.CASCADE, related_name='returned_items')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    returned_quantity = models.FloatField()
    expected_return_date = models.DateField(null=True, blank=True)
    actual_return_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)

    # def clean(self):
    def save(self, *args, **kwargs):
        """
        Validates that the returned quantity does not exceed the quantity in the original IncomingItem.
        """
        # Fetch the original IncomingItem for this operation
        incoming_item = IncomingItem.objects.filter(
            operation=self.incoming_return_operation.incoming_operation,
            category=self.category
        ).first()

        # Validate that the incoming item exists
        if not incoming_item:
            raise ValidationError(f"The category '{self.category.name}' does not exist in the associated incoming operation.")

        # Validate that the returned quantity does not exceed the incoming quantity
        if self.returned_quantity > incoming_item.quantity:
            raise ValidationError(f"The returned quantity ({self.returned_quantity}) exceeds the original quantity ({incoming_item.quantity}) in the incoming operation.")

        # Validate that there is enough stock to return
        stock_item = StockItem.objects.filter(
            stock=self.incoming_return_operation.incoming_operation.stock,
            category=self.category
        ).first()

        if not stock_item:
            raise ValidationError(f"Category '{self.category.name}' does not exist in the specified stock.")

        # Check if there is enough quantity to return
        if self.returned_quantity > stock_item.current_quantity:
            raise ValidationError(f"Cannot return '{self.returned_quantity}' units as the current stock only has '{stock_item.current_quantity}' units.")
        
        # if self.pk is None and StockItem.objects.filter(stock=self.stock, category=self.category).exists():
        #     raise ValidationError(f'The category "{self.category.name}" already exists for the stock "{self.stock.name}".')

    # def save(self, *args, **kwargs):
        """
        Saves the IncomingReturnedItem after validation and adjusts stock quantity.
        """
        # Perform validation
        self.clean()

        # Fetch or create the stock item and adjust quantity
        stock_item, _ = StockItem.objects.get_or_create(
            stock=self.incoming_return_operation.incoming_operation.stock,
            category=self.category
        )

        # Deduct the returned quantity from stock
        stock_item.current_quantity -= Decimal(self.returned_quantity)
        stock_item.save()

        # Proceed with saving the instance
        super().save(*args, **kwargs)


# class OutgoingReturnOperation(models.Model):
#     outgoing_operation = models.ForeignKey(OutgoingOperation, on_delete=models.CASCADE, related_name="returns")
#     return_date = models.DateField()
#     outgoing_date = models.DateTimeField(null=False, editable=False)  # Removed default
#     stock = models.ForeignKey(Stock, on_delete=models.CASCADE, editable=False)
#     beneficiar = models.ForeignKey(Beneficiar, on_delete=models.CASCADE, editable=False)
#     paper_number = models.CharField(max_length=100)
#     deliverer_name = models.CharField(max_length=100)
#     deliverer_id_number = models.CharField(max_length=100)
#     receiver_name = models.CharField(max_length=100)
#     receiver_id_number = models.CharField(max_length=100)
#     statement = models.TextField()

#     def __str__(self):
#         return f'Return from {self.outgoing_operation} on {self.return_date}'

#     # def save(self, *args, **kwargs):
#     #     super().save(*args, **kwargs)  # Removed the automatic assignments here


#     def save(self, *args, **kwargs):
#         if self.outgoing_operation:
#                 self.outgoing_date = self.outgoing_operation.date
#                 self.stock = self.outgoing_operation.stock
#                 self.beneficiar = self.outgoing_operation.beneficiar
#         super().save(*args, **kwargs)


class OutgoingReturnOperation(models.Model):
    outgoing_operation = models.ForeignKey(OutgoingOperation, on_delete=models.CASCADE, related_name="returns")
    return_date = models.DateField()
    outgoing_date = models.DateTimeField(null=False, editable=False)  # Removed default
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE, editable=False)
    beneficiar = models.ForeignKey(Beneficiar, on_delete=models.CASCADE, editable=False)
    paper_number = models.CharField(max_length=100)
    deliverer_name = models.CharField(max_length=100)
    deliverer_id_number = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    receiver_id_number = models.CharField(max_length=100)
    statement = models.TextField()

    def __str__(self):
        return f'Return from {self.outgoing_operation} on {self.return_date}'

    # def clean(self):
    #     # Check if a return operation already exists for this outgoing operation
    #     if OutgoingReturnOperation.objects.filter(outgoing_operation=self.outgoing_operation).exists():
    #         raise ValidationError(f"A return operation for the outgoing operation '{self.outgoing_operation}' already exists.")

    def save(self, *args, **kwargs):
        # self.clean()  # Run the validation when saving
        # Automatically populate fields from the outgoing operation
        if self.outgoing_operation:
            self.outgoing_date = self.outgoing_operation.date
            self.stock = self.outgoing_operation.stock
            self.beneficiar = self.outgoing_operation.beneficiar
        super().save(*args, **kwargs)



class OutgoingReturnedItem(models.Model):
    outgoing_return_operation = models.ForeignKey(OutgoingReturnOperation, on_delete=models.CASCADE, related_name="returned_items")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    returned_quantity = models.FloatField()
    expected_return_date = models.DateField(null=True, blank=True)
    actual_return_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)

   
    def save(self, *args, **kwargs):
        # Fetch the original outgoing operation related to this return operation
        outgoing_operation = self.outgoing_return_operation.outgoing_operation
        
        # Ensure the category of the stock item matches the outgoing item's category
        outgoing_item = OutgoingItem.objects.filter(operation=outgoing_operation, category=self.category).first()
        if not outgoing_item:
            raise ValidationError("The category does not match any item in the original outgoing operation.")

        # Ensure that the returned quantity is not greater than the original outgoing quantity
        if self.returned_quantity > outgoing_item.quantity:
            # raise ValidationError(_("The returned quantity cannot exceed the original outgoing quantity. (available: {outgoing_item.quantity})"))
            raise ValidationError(f"The returned quantity cannot exceed the original outgoing quantity (the original outgoing quantity was: {outgoing_item.quantity}).")

   
        # if self.pk is None and StockItem.objects.filter(stock=self.stock, category=self.category).exists():
        #     raise ValidationError(f'The category "{self.category.name}" already exists for the stock "{self.stock.name}".')

        # Update the stock item in the store by adding the returned quantity
        stock_item, created = StockItem.objects.get_or_create(stock=self.outgoing_return_operation.stock, category=self.category)
        stock_item.current_quantity += Decimal(self.returned_quantity)  # Add the returned quantity
        stock_item.save()

                # Check if there is enough quantity to return
        if self.returned_quantity > stock_item.current_quantity:
            raise ValidationError(f"Cannot return '{self.returned_quantity}' units as the current stock only has '{stock_item.current_quantity}' units.")
        

        # Call the original save method
        super().save(*args, **kwargs)


class DamageOperation(models.Model):
    stock = models.ForeignKey(Stock, on_delete=models.CASCADE)  # The related store/warehouse
    date = models.DateField()  # Date when the damage is recorded
    paper_number = models.CharField(max_length=100)  # Reference number for paperwork
    deliverer_name = models.CharField(max_length=100)
    deliverer_id_number = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    receiver_id_number = models.CharField(max_length=100)
    statement = models.TextField(null=True, blank=True)  # Any additional remarks

    class Meta:
         verbose_name = _("Damage Operation")
         verbose_name_plural = _("Damage Operations")

    def __str__(self):
        return f'Damage {self.stock.name} - {self.date}'


class DamagedItem(models.Model):
    damage_operation = models.ForeignKey(DamageOperation, on_delete=models.CASCADE, related_name='damaged_items')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)  
    damage_quantity = models.PositiveIntegerField()  # The damaged quantity
    reason = models.CharField(max_length=255)  # The reason for the damage
    notes = models.TextField(null=True, blank=True)  # Additional notes

    def __str__(self):
        return f'{self.category.name} - {self.damage_quantity} damaged'

    # def save(self, *args, **kwargs):
    #     # Automatically deduct the damaged quantity from stock
    #     stock_item, created = StockItem.objects.get_or_create(stock=self.damage_operation.stock, category=self.category)
    #     if stock_item.current_quantity >= self.damage_quantity:
    #         stock_item.current_quantity -= self.damage_quantity  # Deduct the damaged quantity from the stock
    #         stock_item.save()
    #     else:
    #         raise ValueError('Not enough stock to cover the damaged quantity.')
    #     super().save(*args, **kwargs)



    def save(self, *args, **kwargs):
        # Fetch stock item and ensure it exists
        stock_item = StockItem.objects.filter(
            stock=self.damage_operation.stock,
            category=self.category
        ).first()

        if not stock_item:
            raise ValidationError(f"Category '{self.category.name}' does not exist in stock '{self.damage_operation.stock.name}'.")

        # Check if stock has enough quantity
        if self.damage_quantity > stock_item.current_quantity:
            raise ValidationError(f"Not enough stock for '{self.category.name}' (available: {stock_item.current_quantity}).")

    # def save(self, *args, **kwargs):
        # self.clean()  # Validate before saving

        # Fetch or create stock item, then adjust the stock quantity
        stock_item, _ = StockItem.objects.get_or_create(
            stock=self.damage_operation.stock,
            category=self.category
        )
        stock_item.current_quantity -= self.damage_quantity
        stock_item.save()

        super().save(*args, **kwargs)



class StockTransferOperation(models.Model):
    from_stock = models.ForeignKey(Stock, related_name='transfers_out', on_delete=models.CASCADE)  # Source store
    to_stock = models.ForeignKey(Stock, related_name='transfers_in', on_delete=models.CASCADE)  # Destination store
    transfer_date = models.DateField()  # Date of the transfer
    paper_number = models.CharField(max_length=100)  # Reference number for paperwork
    deliverer_name = models.CharField(max_length=100)  # Name of the deliverer
    deliverer_id_number = models.CharField(max_length=100)  # ID number of the deliverer
    receiver_name = models.CharField(max_length=100)  # Name of the receiver
    receiver_id_number = models.CharField(max_length=100)  # ID number of the receiver
    statement = models.TextField(null=True, blank=True)  # Any additional remarks

    class Meta:
         verbose_name = _("Stock Transfer Operation")
         verbose_name_plural = _("Stock Transfer Operations")

    # def __str__(self):
    #     return f'Transfer from {self.from_stock.name} to {self.to_stock.name} - {self.transfer_date}'


# class TransferredItem(models.Model):
#     transfer_operation = models.ForeignKey(StockTransferOperation, on_delete=models.PROTECT, related_name='transferred_items')
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)  
#     transferred_quantity = models.PositiveIntegerField()  # The transferred quantity
#     reason = models.CharField(max_length=255)  # The reason for the transfer
#     notes = models.TextField(null=True, blank=True)  # Additional notes

#     def __str__(self):
#         return f'{self.category.name} - {self.transferred_quantity} transferred'

    # def save(self, *args, **kwargs):
    #     # Deduct the transferred quantity from the source store
    #     from_stock_item, created = StockItem.objects.get_or_create(stock=self.transfer_operation.from_stock, category=self.category)
    #     if from_stock_item.current_quantity >= self.transferred_quantity:
    #         from_stock_item.current_quantity -= self.transferred_quantity
    #         from_stock_item.save()
    #     else:
    #         raise ValueError('Not enough stock in the source store to complete the transfer.')
        
    #     # Add the transferred quantity to the destination store
    #     to_stock_item, created = StockItem.objects.get_or_create(stock=self.transfer_operation.to_stock, category=self.category)
    #     to_stock_item.current_quantity += self.transferred_quantity
    #     to_stock_item.save()

    #     super().save(*args, **kwargs)

class TransferredItem(models.Model):
    transfer_operation = models.ForeignKey(StockTransferOperation, on_delete=models.PROTECT, related_name='transferred_items')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)  
    transferred_quantity = models.PositiveIntegerField()  # The transferred quantity
    reason = models.CharField(max_length=255)  # The reason for the transfer
    notes = models.TextField(null=True, blank=True)  # Additional notes

    def __str__(self):
        return f'{self.category.name} - {self.transferred_quantity} transferred'

    # def clean(self):
    #     """
    #     Ensure the transfer is not between the same stock.
    #     """
    #     if self.transfer_operation.from_stock == self.transfer_operation.to_stock:
    #         raise ValidationError("Cannot transfer items between the same stock.")

    def adjust_stock(self):
        """
        Adjust stock quantities for the 'from' and 'to' stocks.
        """
        from_stock_item = StockItem.objects.filter(stock=self.transfer_operation.from_stock, category=self.category).first()
        to_stock_item = StockItem.objects.filter(stock=self.transfer_operation.to_stock, category=self.category).first()

        # تحقق من وجود أصناف المخزون في المصدر والوجهة
        if not from_stock_item or not to_stock_item:
            raise ValidationError("Either the 'from' stock or 'to' stock category does not exist.")

        """
        Ensure the transfer is not between the same stock.
        """
        if self.transfer_operation.from_stock == self.transfer_operation.to_stock:
            raise ValidationError("Cannot transfer items between the same stock.")

        # تحقق من توفر الكمية المطلوبة في المخزن المصدر
        if self.transferred_quantity > from_stock_item.current_quantity:
            raise ValidationError(f"Not enough stock for '{self.category.name}' (available: {from_stock_item.current_quantity}).")


        # خصم الكمية من المخزن المصدر
        from_stock_item.current_quantity -= self.transferred_quantity
        from_stock_item.save()

        # إضافة الكمية إلى المخزن الوجهة
        to_stock_item.current_quantity += self.transferred_quantity
        to_stock_item.save()

    def save(self, *args, **kwargs):
        """
        Override save to adjust stock and save the item.
        """
        # التحقق من البيانات قبل الحفظ
        # self.clean()
        # تعديل الكميات في المخزون
        self.adjust_stock()
        # حفظ العنصر
        super().save(*args, **kwargs)
