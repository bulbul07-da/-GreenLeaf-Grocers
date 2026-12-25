
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import db
from models import Product, Sale, SaleItem
from functools import wraps

billing = Blueprint("billing", __name__)


# Login protection
def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("auth.login"))

        return func(*args, **kwargs)

    return wrapper


# Billing page
@billing.route("/billing", methods=["GET", "POST"])
@login_required
def create_bill():

    all_products = Product.query.order_by(Product.name).all()

    if request.method == "POST":

        try:
            product_ids = request.form.getlist("product_id")
            quantities = request.form.getlist("quantity")

            discount = float(request.form.get("discount", 0))

            if len(product_ids) == 0:
                raise ValueError("Please select at least one product.")

            if len(product_ids) != len(quantities):
                raise ValueError("Invalid billing details.")

            if discount < 0:
                raise ValueError("Discount cannot be negative.")

            cart = {}

            for product_id, quantity in zip(product_ids, quantities):

                product_id = int(product_id)
                quantity = int(quantity)

                if quantity <= 0:
                    raise ValueError("Quantity must be greater than zero.")

                cart[product_id] = cart.get(product_id, 0) + quantity

            subtotal = 0
            bill_items = []

            for product_id, quantity in cart.items():

                product = db.session.get(Product, product_id)

                if product is None:
                    raise ValueError("Selected product was not found.")

                if product.stock_qty < quantity:
                    raise ValueError(
                        f"Not enough stock for {product.name}. "
                        f"Available stock: {product.stock_qty}"
                    )

                item_total = product.unit_price * quantity
                subtotal += item_total

                bill_items.append((product, quantity))

            if discount > subtotal:
                raise ValueError("Discount cannot exceed the bill amount.")

            total = subtotal - discount

            sale = Sale(
                user_id=session["user_id"],
                total_amount=total
            )

            db.session.add(sale)
            db.session.flush()

            for product, quantity in bill_items:

                sale_item = SaleItem(
                    sale_id=sale.sale_id,
                    product_id=product.product_id,
                    quantity=quantity,
                    price=product.unit_price
                )

                product.stock_qty -= quantity
                db.session.add(sale_item)

            db.session.commit()

            flash("Bill generated successfully!", "success")
            return redirect(url_for("billing.receipt", sale_id=sale.sale_id))

        except ValueError as error:
            db.session.rollback()
            flash(str(error), "danger")

        except Exception:
            db.session.rollback()
            flash("Unable to generate bill. Please try again.", "danger")

    return render_template("billing.html", products=all_products)
@billing.route("/receipt/<int:sale_id>")
@login_required
def receipt(sale_id):
    sale = Sale.query.filter_by(
        sale_id=sale_id,
        user_id=session["user_id"]
    ).first_or_404()

    items = db.session.query(SaleItem, Product).join(
        Product,
        SaleItem.product_id == Product.product_id
    ).filter(
        SaleItem.sale_id == sale_id
    ).all()

    return render_template(
        "receipt.html",
        sale=sale,
        items=items
    )
