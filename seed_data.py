
import random
from datetime import date, time, timedelta

from app import app
from database import db
from models import User, Product, Sale, SaleItem


random.seed(42)

product_names = [
    "Basmati Rice", "Sugar", "Salt", "Cooking Oil", "Wheat Flour",
    "Toor Dal", "Moong Dal", "Chana Dal", "Urad Dal", "Masoor Dal",
    "Tea", "Coffee", "Milk Powder", "Biscuits", "Bread",
    "Pasta", "Macaroni", "Noodles", "Cornflakes", "Oats",
    "Peanuts", "Almonds", "Cashews", "Raisins", "Jaggery",
    "Turmeric Powder", "Red Chilli Powder", "Coriander Powder",
    "Cumin Seeds", "Mustard Seeds", "Black Pepper", "Cardamom",
    "Cinnamon", "Cloves", "Garam Masala", "Tomato Ketchup",
    "Soy Sauce", "Vinegar", "Jam", "Honey", "Corn Flour",
    "Besan", "Suji", "Poha", "Murmura", "Papad",
    "Pickle", "Ghee", "Butter", "Cheese"
]

categories = [
    "Grocery", "Dairy", "Snacks", "Beverages", "Spices"
]


with app.app_context():

    admin = User.query.filter_by(role="admin").first()

    if not admin:
        print("Admin user not found. Please create an admin account first.")

    else:

        # Create products without deleting existing products
        for name in product_names:

            existing = Product.query.filter_by(name=name).first()

            if not existing:
                product = Product(
                    name=name,
                    category=random.choice(categories),
                    unit_price=round(random.uniform(20, 300), 2),
                    stock_qty=random.randint(30, 150),
                    reorder_level=random.randint(5, 15),
                    expiry_date=date(2027, 1, 1)
                    + timedelta(days=random.randint(30, 600))
                )

                db.session.add(product)

        db.session.commit()

        products = Product.query.all()

        print("Products available:", len(products))

        # Generate sales until database has 500 sales records
        existing_sales = Sale.query.count()
        required_sales = max(0, 500 - existing_sales)

        start_date = date(2026, 1, 1)
        end_date = date(2026, 12, 24)
        total_days = (end_date - start_date).days

        for _ in range(required_sales):

            sale_date = start_date + timedelta(
                days=random.randint(0, total_days)
            )

            sale = Sale(
                sale_date=sale_date,
                sale_time=time(
                    random.randint(9, 21),
                    random.randint(0, 59),
                    random.randint(0, 59)
                ),
                user_id=admin.user_id,
                total_amount=0
            )

            db.session.add(sale)
            db.session.flush()

            selected_products = random.sample(
                products,
                random.randint(1, 4)
            )

            total_amount = 0

            for product in selected_products:

                quantity = random.randint(1, 5)
                price = product.unit_price

                item_total = quantity * price
                total_amount += item_total

                sale_item = SaleItem(
                    sale_id=sale.sale_id,
                    product_id=product.product_id,
                    quantity=quantity,
                    price=price
                )

                db.session.add(sale_item)

            sale.total_amount = round(total_amount, 2)

        db.session.commit()

        print("Database seeding completed!")
        print("Total Products:", Product.query.count())
        print("Total Sales:", Sale.query.count())
