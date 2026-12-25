
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database import db
from models import Product
from datetime import datetime, date, timedelta
from functools import wraps

products = Blueprint("products", __name__)


# Admin access protection
def admin_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("auth.login"))

        if session.get("role") != "admin":
            flash("Only admin can manage products!", "danger")
            return redirect(url_for("dashboard"))

        return func(*args, **kwargs)

    return wrapper


# View and search products
@products.route("/products")
@admin_required
def product_list():

    search = request.args.get("search", "").strip()

    query = Product.query

    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    all_products = query.order_by(Product.name).all()

    return render_template(
        "products.html",
        products=all_products,
        search=search
    )


# Add product
@products.route("/products/add", methods=["GET", "POST"])
@admin_required
def add_product():

    if request.method == "POST":

        try:
            name = request.form.get("name", "").strip()
            category = request.form.get("category", "").strip()
            unit_price = float(request.form.get("unit_price", 0))
            stock_qty = int(request.form.get("stock_qty", 0))
            reorder_level = int(request.form.get("reorder_level", 10))

            expiry_text = request.form.get("expiry_date", "").strip()
            expiry_date = (
                datetime.strptime(expiry_text, "%Y-%m-%d").date()
                if expiry_text else None
            )

            if not name or not category:
                raise ValueError("Product name and category are required.")

            if unit_price <= 0 or stock_qty < 0 or reorder_level < 0:
                raise ValueError("Enter a valid price and non-negative stock values.")

            product = Product(
                name=name,
                category=category,
                unit_price=unit_price,
                stock_qty=stock_qty,
                reorder_level=reorder_level,
                expiry_date=expiry_date
            )

            db.session.add(product)
            db.session.commit()

            flash("Product added successfully!", "success")
            return redirect(url_for("products.product_list"))

        except ValueError as error:
            db.session.rollback()
            flash(str(error), "danger")

        except Exception:
            db.session.rollback()
            flash("Unable to add product. Please try again.", "danger")

    return render_template("add_product.html")


# Edit product
@products.route("/products/edit/<int:product_id>", methods=["GET", "POST"])
@admin_required
def edit_product(product_id):

    product = db.session.get(Product, product_id)

    if product is None:
        flash("Product not found!", "danger")
        return redirect(url_for("products.product_list"))

    if request.method == "POST":

        try:
            name = request.form.get("name", "").strip()
            category = request.form.get("category", "").strip()
            unit_price = float(request.form.get("unit_price", 0))
            stock_qty = int(request.form.get("stock_qty", 0))
            reorder_level = int(request.form.get("reorder_level", 10))

            expiry_text = request.form.get("expiry_date", "").strip()
            expiry_date = (
                datetime.strptime(expiry_text, "%Y-%m-%d").date()
                if expiry_text else None
            )

            if not name or not category:
                raise ValueError("Name and category are required.")

            if unit_price <= 0 or stock_qty < 0 or reorder_level < 0:
                raise ValueError("Enter valid price and stock values.")

            product.name = name
            product.category = category
            product.unit_price = unit_price
            product.stock_qty = stock_qty
            product.reorder_level = reorder_level
            product.expiry_date = expiry_date

            db.session.commit()

            flash("Product updated successfully!", "success")
            return redirect(url_for("products.product_list"))

        except ValueError as error:
            db.session.rollback()
            flash(str(error), "danger")

        except Exception:
            db.session.rollback()
            flash("Unable to update product.", "danger")

    return render_template("edit_product.html", product=product)


# Delete product
@products.route("/products/delete/<int:product_id>", methods=["POST"])
@admin_required
def delete_product(product_id):

    product = db.session.get(Product, product_id)

    if product is None:
        flash("Product not found!", "danger")
    else:
        try:
            db.session.delete(product)
            db.session.commit()
            flash("Product deleted successfully!", "success")

        except Exception:
            db.session.rollback()
            flash("This product may have existing sales records. It cannot be deleted.", "danger")

    return redirect(url_for("products.product_list"))

# Low Stock and Near Expiry Alerts
@products.route("/products/alerts")
@admin_required
def product_alerts():

    # Find products with low stock
    low_stock_products = Product.query.filter(
        Product.stock_qty <= Product.reorder_level
    ).all()

    # Calculate next 15 days
    today = date.today()
    next_15_days = today + timedelta(days=15)

    # Find products expiring within 15 days
    expiring_products = Product.query.filter(
        Product.expiry_date >= today,
        Product.expiry_date <= next_15_days
    ).all()

    return render_template(
        "alerts.html",
        low_stock_products=low_stock_products,
        expiring_products=expiring_products
    )


# Expired Products Report
@products.route("/products/expired")
@admin_required
def expired_products():

    today = date.today()

    expired_items = Product.query.filter(
        Product.expiry_date < today
    ).order_by(Product.expiry_date).all()

    return render_template(
        "expired_products.html",
        expired_products=expired_items
    )
