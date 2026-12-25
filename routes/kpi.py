from flask import Blueprint, render_template
from sqlalchemy import func

from database import db
from models import Sale, Product
from routes.reports import admin_required


kpi = Blueprint("kpi", __name__)


@kpi.route("/kpi")
@admin_required
def kpi_dashboard():

    # 1. Total Revenue
    total_revenue = db.session.query(
        func.coalesce(func.sum(Sale.total_amount), 0)
    ).scalar()

    # 2. Total Bills
    total_bills = Sale.query.count()

    # 3. Average Bill Value
    average_bill = (
        total_revenue / total_bills
        if total_bills > 0 else 0
    )

    # 4. Low Stock Products
    low_stock = Product.query.filter(
        Product.stock_qty <= Product.reorder_level
    ).count()

    return render_template(
        "kpi.html",
        total_revenue=total_revenue,
        total_bills=total_bills,
        average_bill=average_bill,
        low_stock=low_stock
    )
