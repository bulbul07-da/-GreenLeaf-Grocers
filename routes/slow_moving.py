from flask import Blueprint, render_template
from datetime import date, timedelta
from sqlalchemy import func
from models import Product, Sale, SaleItem
from routes.reports import admin_required

slow_moving = Blueprint("slow_moving", __name__)


@slow_moving.route("/reports/slow-moving")
@admin_required
def slow_moving_report():

    last_30_days = date.today() - timedelta(days=30)

    sold_products = (
        SaleItem.query
        .join(Sale, SaleItem.sale_id == Sale.sale_id)
        .with_entities(
            SaleItem.product_id,
            func.sum(SaleItem.quantity).label("total_sold")
        )
        .filter(Sale.sale_date >= last_30_days)
        .group_by(SaleItem.product_id)
        .subquery()
    )

    products = (
        Product.query
        .outerjoin(
            sold_products,
            Product.product_id == sold_products.c.product_id
        )
        .with_entities(
            Product,
            func.coalesce(sold_products.c.total_sold, 0).label("total_sold")
        )
        .order_by(func.coalesce(sold_products.c.total_sold, 0))
        .all()
    )

    return render_template(
        "slow_moving.html",
        products=products
    )
