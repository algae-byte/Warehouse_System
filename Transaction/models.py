from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import ValidationError

# Create your models here.
class Type(models.TextChoices):
    DELIVERY = 'Delivery'
    RECEIVING = 'Receiving'
    ADJUSTMENT = 'Adjustment'
    TRANSFER = 'Transfer'
    PULLOUT = 'Pull-out'

class TransactionType(models.Model):
    name = models.CharField(
        max_length=20,
        blank=False,
        null=False,
        choices=Type.choices,
        default=Type.DELIVERY,
        unique=True)
    description = models.TextField(blank=True)
    is_deleted = models.BooleanField(default=False)
    def __str__ (self):
        return f'{self.name}'
    
class Status(models.TextChoices):
    ON_HOLD = 'On-hold'
    PROCESSED = 'Processed'
    DELIVERED = 'Delivered'
    CANCELLED = 'Cancelled'
    ONGOING = 'Ongoing'
    
class Transaction(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, editable=False)
    updated_at = models.DateTimeField(auto_now=True)
    transactionType  = models.ForeignKey(
        "Transaction.TransactionType",
        null=False,
        blank=False,
        default=1,
        on_delete=models.CASCADE
    )
    status = models.CharField(choices=Status.choices, max_length=20, default=Status.ON_HOLD)
    description = models.TextField(blank=True)

    # source
    source_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name='transaction_source',
        null=False,
        blank=False,
        default=0
    )
    source_object_id = models.PositiveBigIntegerField(null=False, blank=False, default=0)
    source = GenericForeignKey('source_content_type', 'source_object_id')

    # destination
    destination_content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name='transaction_destination',
        null=False,
        blank=False,
        default=0
    )
    destination_object_id = models.PositiveBigIntegerField(null=False, blank=False, default=0)
    destination = GenericForeignKey('destination_content_type', 'destination_object_id')
    is_deleted = models.BooleanField(default=False)

    def __str__(self):
        return f'Transaction {self.id} - {self.transactionType.name} - {self.source_content_type}{self.source_object_id} > {self.destination_content_type}{self.destination_object_id}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # if transaction is marked as deleted, mark all related items as deleted
        if self.is_deleted:
            self.transaction_items.all().update(is_deleted=True)

    # validators
    def clean(self):
        allowed_models = {'customer', 'outlet', 'supplier', 'warehouse'}
        def validate_pair(content_type_field, object_id_field, label):
            ct = getattr(self, content_type_field)
            oid = getattr(self, object_id_field)
            if ct and not oid:
                raise ValidationError({object_id_field: f"{label}: object id required when content type is set."})
            if oid and not ct:
                raise ValidationError({content_type_field: f"{label}: content type required when object id is set."})
            if ct and ct.model not in allowed_models:
                raise ValidationError({content_type_field: f"{label}: invalid target model '{ct.app_label}.{ct.model}'. Allowed: {', '.join(sorted(allowed_models))}."})
        validate_pair('source_content_type', 'source_object_id', 'source')
        validate_pair('destination_content_type', 'destination_object_id', 'destination')

class Condition_Choices(models.TextChoices):
    NEW_GOOD = 'New/Good'
    DAMAGED = 'Damaged'
    EXPIRED = 'Expired'
    RETURNED = 'Returned'
    REFURBISHED = 'Refurbished'

class TransactionItems(models.Model):
    product = models.ForeignKey(
        "Product.Product",
        null=False,
        blank=False,
        related_name='transaction_items',
        on_delete=models.CASCADE
    )
    quantity = models.FloatField(
        null=False,
        blank=False,
        default=1.0
        )
    price_at_transaction = models.FloatField(
        null=False,
        blank=False,
        default=0.0
    )
    transaction = models.ForeignKey(
        "Transaction.Transaction",
        null=False,
        blank=False,
        related_name='transaction_items',
        on_delete=models.CASCADE
    )
    
    condition = models.CharField(
        max_length=50,
        choices=Condition_Choices.choices,
        blank=False,
        default=Condition_Choices.NEW_GOOD,
        help_text="Condition of the product during transaction"
    )
    batch = models.CharField(
        max_length=50,
        blank=True
    )
    is_deleted = models.BooleanField(default=False)

    def delete_transaction(self):
        transaction_items = self
        transaction = transaction_items.transaction
        if transaction.is_deleted:
            self.is_deleted = True
            self.save()

    class Meta:
        unique_together = ['product', 'condition', 'batch']
        verbose_name_plural = "Transaction Items"
