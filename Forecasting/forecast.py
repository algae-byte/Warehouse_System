# Transaction/forecast.py
from datetime import timedelta, date
from django.utils import timezone
from django.contrib.contenttypes.models import ContentType
from Warehouse.models import Warehouse
from Transaction.models import TransactionItems, Status

def forecast_next_week_product(product_id, weeks=8):

    today = timezone.now().date()
    start_date = today - timedelta(weeks=weeks)
    transactions = TransactionItems.objects.filter(
        product_id=product_id,
        transaction__status__in=[Status.PROCESSED, Status.DELIVERED],
        transaction__created_at__date__gte=start_date
    )

    weekly_sales = {}
    for item in transactions:
        week_start = item.transaction.created_at.date() - timedelta(days=item.transaction.created_at.weekday())
        weekly_sales[week_start] = weekly_sales.get(week_start, 0) + item.quantity

    if not weekly_sales:
        return 0

    weeks_sorted = sorted(weekly_sales.keys())
    sales_values = [weekly_sales[w] for w in weeks_sorted]

    if len(sales_values) > 1:
        trend = (sales_values[-1] - sales_values[0]) / (len(sales_values)-1)
        forecasted = max(sales_values[-1] + trend, 0)
    else:
        forecasted = sales_values[0]

    return forecasted

def forecast_next_week_warehouse(warehouse_id, product_id, weeks=8):
    from django.utils import timezone
    from datetime import timedelta
    from Transaction.models import TransactionItems, Status
    from django.contrib.contenttypes.models import ContentType
    from .models import Forecast

    today = timezone.now().date()
    start_date = today - timedelta(weeks=weeks)
    warehouse_ct = ContentType.objects.get_for_model(Warehouse)

    transactions = TransactionItems.objects.filter(
    product_id=product_id,
    transaction__status__in=[Status.PROCESSED, Status.DELIVERED],
    transaction__destination_content_type=warehouse_ct,
    transaction__destination_object_id=warehouse_id,
    transaction__created_at__date__gte=start_date
    )

    weekly_sales = {}
    for item in transactions:
        week_start = item.transaction.created_at.date() - timedelta(days=item.transaction.created_at.weekday())
        weekly_sales[week_start] = weekly_sales.get(week_start, 0) + item.quantity

    if not weekly_sales:
        forecasted = 0
    else:
        weeks_sorted = sorted(weekly_sales.keys())
        sales_values = [weekly_sales[w] for w in weeks_sorted]
        if len(sales_values) > 1:
            trend = (sales_values[-1] - sales_values[0]) / (len(sales_values)-1)
            forecasted = max(sales_values[-1] + trend, 0)
        else:
            forecasted = sales_values[0]

        # Save forecast in DB - creating new record each time to track forecast history
        week_start_next = weeks_sorted[-1] + timedelta(days=7)
        Forecast.objects.create(
            product_id=product_id,
            warehouse_id=warehouse_id,
            week_start=week_start_next,
            quantity_forecasted=forecasted
        )

    return forecasted