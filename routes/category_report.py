
from flask import Blueprint, render_template
from models import Product, SaleItem
from routes.reports import admin_required
from sqlalchemy import func

category_report = Blueprint("category_report", __name__)


@category_report.route("/reports/category")
@admin_required
def category_sales():

    category_data = (
        SaleItem.query
        .join(Product, SaleItem.product_id == Product.product_id)
        .with_entities(
            Product.category.label("category_name"),
            func.sum(SaleItem.quantity).label("total_quantity"),
            func.sum(SaleItem.quantity * SaleItem.price).label("total_revenue")
        )
        .group_by(Product.category)
        .order_by(func.sum(SaleItem.quantity).desc())
        .all()
    )

    return render_template(
        "category_report.html",
        category_data=category_data
    )
