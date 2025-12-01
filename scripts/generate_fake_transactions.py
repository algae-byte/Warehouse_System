# seeds/full_seed.py
import random
import string
from datetime import timedelta
from django.utils import timezone
from django.contrib.contenttypes.models import ContentType

# Models (you confirmed these paths)
from Warehouse.models import Warehouse
from Product.models import Product
from Brand.models import Brand
from Transaction.models import Transaction, TransactionItems, TransactionType, Type, Status
from Customer.models import Customer
from Supplier.models import Supplier
from Outlet.models import Outlet

# ---------------------------
# Helpers
# ---------------------------
def generate_unique_sku():
    """3 letters + 5 digits, retry until unique"""
    while True:
        letters = ''.join(random.choices(string.ascii_uppercase, k=3))
        numbers = ''.join(random.choices(string.digits, k=5))
        sku = f"{letters}{numbers}"
        if not Product.objects.filter(sku=sku).exists():
            return sku

def generate_unique_code():
    """5-digit code unique"""
    while True:
        code = str(random.randint(10000, 99999))
        if not Product.objects.filter(code=code).exists():
            return code

def random_datetime_last_8_weeks():
    now = timezone.now()
    days_ago = random.randint(0, 56)
    seconds = random.randint(0, 86400)
    return now - timedelta(days=days_ago, seconds=seconds)

# ---------------------------
# Create auxiliary records
# ---------------------------
def create_warehouses(n=3):
    if Warehouse.objects.count() < n:
        for i in range(1, n+1):
            Warehouse.objects.create(
                name=f"Warehouse {i}",
                location=f"Location {i}",
                description=f"Auto-generated warehouse {i}"
            )
    return list(Warehouse.objects.all())

def create_brand():
    brand, _ = Brand.objects.get_or_create(name="General Brand")
    return brand

def create_products(brand, warehouses, min_products=10):
    if Product.objects.count() < min_products:
        product_names = [
            "Pancit Canton Sweet & Spicy",
            "Pancit Canton Hot Chili",
            "Lucky Me Chicken Noodles",
            "Argentina Corned Beef",
            "Coke 1.5L",
            "Sprite 1.5L",
            "Royal Orange 1.5L",
            "Century Tuna Hot & Spicy",
            "Skyflakes Crackers",
            "Oreo Cookies"
        ]
        for name in product_names:
            Product.objects.create(
                name=name,
                brand=brand,
                price=random.randint(10, 150),
                sku=generate_unique_sku(),
                warehouse=random.choice(warehouses),  # if Product model has a default warehouse FK
                code=generate_unique_code()
            )
    return list(Product.objects.all())

def create_customers():
    if Customer.objects.count() < 5:
        customer_names = [
            "Juan Dela Cruz",
            "Maria Santos",
            "Carlo Mendoza",
            "Anna Rivera",
            "Mark Villanueva"
        ]
        for name in customer_names:
            email_slug = name.lower().replace(" ", ".")
            Customer.objects.create(
                full_name=name,
                description=f"Auto-generated customer {name}",
                email=f"{email_slug}@example.com",
                contact_number=f"09{random.randint(100000000, 999999999)}",
                is_deleted=False
            )
    return list(Customer.objects.all())

def create_suppliers():
    if Supplier.objects.count() < 5:
        supplier_names = [
            "Prime Distribution Corp.",
            "SuperFoods Trading",
            "Metro Wholesale Supplies",
            "NorthPoint Enterprises",
            "Island Goods Importers"
        ]
        for name in supplier_names:
            slug = name.lower().replace(" ", "")
            Supplier.objects.create(
                name=name,
                address=f"{random.randint(10,99)} Industrial Road",
                description=f"Auto-generated supplier {name}",
                contact_number=f"09{random.randint(100000000, 999999999)}",
                email=f"{slug}@supplier.com",
                is_deleted=False
            )
    return list(Supplier.objects.all())

def create_outlets():
    if Outlet.objects.count() < 5:
        outlet_names = [
            "Outlet A",
            "Outlet B",
            "Outlet C",
            "Outlet D",
            "Outlet E"
        ]
        for idx, name in enumerate(outlet_names, start=1):
            Outlet.objects.create(
                code=f"OUT-{idx:03}",
                name=name,
                address=f"{random.randint(100,999)} Market Street",
                description=f"Auto-generated outlet {name}",
                is_deleted=False
            )
    return list(Outlet.objects.all())

def create_transaction_types():
    # Create TransactionType entries for each value in Type
    for t_name in Type.values:
        TransactionType.objects.get_or_create(name=t_name)

    receiving_type = TransactionType.objects.get(name=Type.RECEIVING)
    delivery_type = TransactionType.objects.get(name=Type.DELIVERY)
    transfer_type = TransactionType.objects.get(name=Type.TRANSFER)
    return receiving_type, delivery_type, transfer_type

# ---------------------------
# Main run()
# ---------------------------
def run():
    print("🔧 Starting full seed: warehouses, products, customers, suppliers, outlets, transactions...\n")

    # 1. Warehouses
    warehouses = create_warehouses(n=3)
    print(f"🏭 Warehouses: {len(warehouses)} created/available")

    # 2. Brand
    brand = create_brand()

    # 3. Products
    products = create_products(brand, warehouses, min_products=10)
    print(f"📦 Products: {len(products)} created/available")

    # 4. Customers / Suppliers / Outlets
    customers = create_customers()
    suppliers = create_suppliers()
    outlets = create_outlets()
    print(f"👥 Customers: {len(customers)}, 🏭 Suppliers: {len(suppliers)}, 🏬 Outlets: {len(outlets)}")

    # 5. Transaction Types
    receiving_type, delivery_type, transfer_type = create_transaction_types()

    # Content types
    warehouse_ct = ContentType.objects.get_for_model(Warehouse)
    supplier_ct = ContentType.objects.get_for_model(Supplier)
    customer_ct = ContentType.objects.get_for_model(Customer)
    outlet_ct = ContentType.objects.get_for_model(Outlet)

    # In-memory stock map to guarantee no negative stock
    warehouse_stock = {w.id: {p.id: 0 for p in products} for w in warehouses}

    # 6. INITIAL RECEIVING: give each warehouse an initial stock for each product
    print("📥 Creating initial receiving transactions (one per product per warehouse)...")
    for warehouse in warehouses:
        for product in products:
            qty = random.randint(50, 200)
            transaction = Transaction.objects.create(
                transactionType=receiving_type,
                status=Status.DELIVERED,
                source_content_type=None,
                destination_content_type=warehouse_ct,
                source_object_id=None,
                destination_object_id=warehouse.id,
                description=f"Initial receiving of {product.name}"
            )

            # randomize timestamp
            created_date = random_datetime_last_8_weeks()
            Transaction.objects.filter(id=transaction.id).update(
                created_at=created_date,
                updated_at=created_date
            )

            TransactionItems.objects.create(
                transaction=transaction,
                product=product,
                quantity=qty,
                price_at_transaction=product.price,
                condition="New/Good",
                batch=str(random.randint(10000,99999))
            )

            warehouse_stock[warehouse.id][product.id] += qty

    # 7. SUPPLIER → WAREHOUSE deliveries (incoming)
    print("📦 Creating supplier → warehouse deliveries...")
    suppliers_list = suppliers
    for _ in range(40):
        supplier = random.choice(suppliers_list)
        warehouse = random.choice(warehouses)
        product = random.choice(products)
        qty = random.randint(20, 150)

        transaction = Transaction.objects.create(
            transactionType=receiving_type,
            status=Status.DELIVERED,
            source_content_type=supplier_ct,
            destination_content_type=warehouse_ct,
            source_object_id=supplier.id,
            destination_object_id=warehouse.id,
            description=f"Supplier {supplier.name} delivered {product.name}"
        )

        created_date = random_datetime_last_8_weeks()
        Transaction.objects.filter(id=transaction.id).update(
            created_at=created_date,
            updated_at=created_date
        )

        TransactionItems.objects.create(
            transaction=transaction,
            product=product,
            quantity=qty,
            price_at_transaction=product.price,
            condition="New/Good",
            batch=str(random.randint(10000,99999))
        )

        warehouse_stock[warehouse.id][product.id] += qty

    # 8. WAREHOUSE → CUSTOMER deliveries (outgoing)
    print("🚚 Creating warehouse → customer deliveries...")
    customers_list = customers
    for _ in range(50):
        warehouse = random.choice(warehouses)
        customer = random.choice(customers_list)

        # choose only products with stock to avoid negatives
        available = [p for p in products if warehouse_stock[warehouse.id][p.id] > 0]
        if not available:
            continue

        product = random.choice(available)
        max_qty = warehouse_stock[warehouse.id][product.id]
        qty = random.randint(1, max_qty)

        transaction = Transaction.objects.create(
            transactionType=delivery_type,
            status=Status.DELIVERED,
            source_content_type=warehouse_ct,
            destination_content_type=customer_ct,
            source_object_id=warehouse.id,
            destination_object_id=customer.id,
            description=f"Delivered {product.name} to customer {customer.full_name}"
        )

        created_date = random_datetime_last_8_weeks()
        Transaction.objects.filter(id=transaction.id).update(
            created_at=created_date,
            updated_at=created_date
        )

        TransactionItems.objects.create(
            transaction=transaction,
            product=product,
            quantity=qty,
            price_at_transaction=product.price,
            condition="New/Good",
            batch=str(random.randint(10000,99999))
        )

        warehouse_stock[warehouse.id][product.id] -= qty

    # 9. WAREHOUSE → OUTLET deliveries (outgoing)
    print("🏬 Creating warehouse → outlet deliveries...")
    outlets_list = outlets
    for _ in range(50):
        warehouse = random.choice(warehouses)
        outlet = random.choice(outlets_list)

        available = [p for p in products if warehouse_stock[warehouse.id][p.id] > 0]
        if not available:
            continue

        product = random.choice(available)
        max_qty = warehouse_stock[warehouse.id][product.id]
        qty = random.randint(1, max_qty)

        transaction = Transaction.objects.create(
            transactionType=delivery_type,
            status=Status.DELIVERED,
            source_content_type=warehouse_ct,
            destination_content_type=outlet_ct,
            source_object_id=warehouse.id,
            destination_object_id=outlet.id,
            description=f"Delivered {product.name} to outlet {outlet.name}"
        )

        created_date = random_datetime_last_8_weeks()
        Transaction.objects.filter(id=transaction.id).update(
            created_at=created_date,
            updated_at=created_date
        )

        TransactionItems.objects.create(
            transaction=transaction,
            product=product,
            quantity=qty,
            price_at_transaction=product.price,
            condition="New/Good",
            batch=str(random.randint(10000,99999))
        )

        warehouse_stock[warehouse.id][product.id] -= qty

    # 10. WAREHOUSE ↔ WAREHOUSE transfers (in/out)
    print("🔁 Creating warehouse ↔ warehouse transfers...")
    for _ in range(60):
        source = random.choice(warehouses)
        dest_choices = [w for w in warehouses if w != source]
        if not dest_choices:
            continue
        destination = random.choice(dest_choices)

        available = [p for p in products if warehouse_stock[source.id][p.id] > 0]
        if not available:
            continue

        product = random.choice(available)
        max_qty = warehouse_stock[source.id][product.id]
        qty = random.randint(1, max_qty)

        transaction = Transaction.objects.create(
            transactionType=transfer_type,
            status=Status.DELIVERED,
            source_content_type=warehouse_ct,
            destination_content_type=warehouse_ct,
            source_object_id=source.id,
            destination_object_id=destination.id,
            description=f"Transfer {product.name} from {source.name} to {destination.name}"
        )

        created_date = random_datetime_last_8_weeks()
        Transaction.objects.filter(id=transaction.id).update(
            created_at=created_date,
            updated_at=created_date
        )

        TransactionItems.objects.create(
            transaction=transaction,
            product=product,
            quantity=qty,
            price_at_transaction=product.price,
            condition="New/Good",
            batch=str(random.randint(10000,99999))
        )

        # update in-memory stock
        warehouse_stock[source.id][product.id] -= qty
        warehouse_stock[destination.id][product.id] += qty

    print("✔ Finished seeding warehouse data with no negative stock.\n")
