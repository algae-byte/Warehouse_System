from django.db import migrations


def create_transaction_types(apps, schema_editor):
    TransactionType = apps.get_model('Transaction', 'TransactionType')
    # Values taken from Transaction.models.Type
    choices = [
        'Delivery',
        'Receiving',
        'Adjustment',
        'Transfer',
        'Pull-out',
    ]
    for name in choices:
        TransactionType.objects.get_or_create(name=name, defaults={'description': ''})


def reverse_create_transaction_types(apps, schema_editor):
    TransactionType = apps.get_model('Transaction', 'TransactionType')
    TransactionType.objects.filter(name__in=['Delivery', 'Receiving', 'Adjustment', 'Transfer', 'Pull-out']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('Transaction', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_transaction_types, reverse_create_transaction_types),
    ]
