
from flask import Blueprint, render_template
from models import Product, SaleItem
from routes.reports import admin_required
from sqlalchemy import func

top_products = Blueprint("top_products", __name__)


@top_products.route("/reports/top-products")
@admin_required
def top_selling_products():

    top_products_data = (
        SaleItem.query
        .join(Product, SaleItem.product_id == Product.product_id)
        .with_entities(
            Product.name.label("product_name"),
            func.sum(SaleItem.quantity).label("total_quantity"),
            func.sum(SaleItem.quantity * SaleItem.price).label("total_revenue")
        )
        .group_by(Product.product_id, Product.name)
        .order_by(func.sum(SaleItem.quantity).desc())
        .limit(10)
        .all()
    )

    return render_template(
        "top_products.html",
        top_products=top_products_data
    )
