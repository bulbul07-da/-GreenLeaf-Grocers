
from flask import Blueprint, render_template
from models import Product
from routes.products import admin_required
from datetime import date, timedelta

inventory_summary = Blueprint("inventory_summary", __name__)


@inventory_summary.route("/inventory/summary")
@admin_required
def inventory_report():

    today = date.today()
    next_15_days = today + timedelta(days=15)

    total_products = Product.query.count()

    total_stock = sum(
        product.stock_qty for product in Product.query.all()
    )

    low_stock_count = Product.query.filter(
        Product.stock_qty <= Product.reorder_level
    ).count()

    near_expiry_count = Product.query.filter(
        Product.expiry_date >= today,
        Product.expiry_date <= next_15_days
    ).count()

    expired_count = Product.query.filter(
        Product.expiry_date < today
    ).count()

    return render_template(
        "inventory_summary.html",
        total_products=total_products,
        total_stock=total_stock,
        low_stock_count=low_stock_count,
        near_expiry_count=near_expiry_count,
        expired_count=expired_count
    )
