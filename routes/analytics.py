
from flask import Blueprint, render_template
from models import Sale, SaleItem, Product
from routes.reports import admin_required
from sqlalchemy import func

analytics = Blueprint("analytics", __name__)


@analytics.route("/analytics")
@admin_required
def analytics_dashboard():

    daily_sales = (
        Sale.query
        .with_entities(
            Sale.sale_date,
            func.sum(Sale.total_amount).label("revenue")
        )
        .group_by(Sale.sale_date)
        .order_by(Sale.sale_date)
        .all()
    )

    monthly_sales = (
        Sale.query
        .with_entities(
            func.strftime('%Y-%m', Sale.sale_date).label("month"),
            func.sum(Sale.total_amount).label("revenue")
        )
        .group_by(func.strftime('%Y-%m', Sale.sale_date))
        .order_by(func.strftime('%Y-%m', Sale.sale_date))
        .all()
    )

    top_products = (
        SaleItem.query
        .join(Product, SaleItem.product_id == Product.product_id)
        .with_entities(
            Product.name.label("name"),
            func.sum(SaleItem.quantity).label("quantity")
        )
        .group_by(Product.product_id, Product.name)
        .order_by(func.sum(SaleItem.quantity).desc())
        .limit(5)
        .all()
    )

    daily_labels = [
        sale.sale_date.strftime("%Y-%m-%d")
        for sale in daily_sales
    ]

    daily_values = [
        float(sale.revenue or 0)
        for sale in daily_sales
    ]

    monthly_labels = [
        sale.month for sale in monthly_sales
    ]

    monthly_values = [
        float(sale.revenue or 0)
        for sale in monthly_sales
    ]

    product_labels = [
        product.name for product in top_products
    ]

    product_values = [
        int(product.quantity or 0)
        for product in top_products
    ]

    return render_template(
        "analytics.html",
        daily_labels=daily_labels,
        daily_values=daily_values,
        monthly_labels=monthly_labels,
        monthly_values=monthly_values,
        product_labels=product_labels,
        product_values=product_values
    )
