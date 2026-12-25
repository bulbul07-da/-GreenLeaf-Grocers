from flask import Blueprint, render_template, request
from datetime import datetime
from sqlalchemy import func

from models import Sale
from routes.reports import admin_required

date_filter = Blueprint("date_filter", __name__)


@date_filter.route("/reports/date-filter", methods=["GET", "POST"])
@admin_required
def date_filter_report():

    start_date = request.values.get("start_date", "")
    end_date = request.values.get("end_date", "")

    sales = []
    total_revenue = 0
    total_bills = 0

    if start_date and end_date:

        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()

            if start > end:
                raise ValueError("Start date cannot be after end date.")

            sales = (
                Sale.query
                .filter(Sale.sale_date >= start)
                .filter(Sale.sale_date <= end)
                .order_by(Sale.sale_date.desc())
                .all()
            )

            total_revenue = sum(
                sale.total_amount for sale in sales
            )

            total_bills = len(sales)

        except ValueError:
            sales = []
            total_revenue = 0
            total_bills = 0

    return render_template(
        "date_filter.html",
        sales=sales,
        start_date=start_date,
        end_date=end_date,
        total_revenue=total_revenue,
        total_bills=total_bills
    )
