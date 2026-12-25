
from flask import Blueprint, render_template
from models import Sale
from routes.reports import admin_required
from sqlalchemy import func

monthly_report = Blueprint("monthly_report", __name__)

@monthly_report.route("/reports/monthly")
@admin_required
def monthly_sales():

    monthly_sales = (
        Sale.query
        .with_entities(
            func.strftime('%Y-%m', Sale.sale_date).label("month"),
            func.count(Sale.sale_id).label("total_bills"),
            func.sum(Sale.total_amount).label("total_revenue")
        )
        .group_by(func.strftime('%Y-%m', Sale.sale_date))
        .order_by(func.strftime('%Y-%m', Sale.sale_date).desc())
        .all()
    )

    return render_template(
        "monthly_report.html",
        monthly_sales=monthly_sales
    )
