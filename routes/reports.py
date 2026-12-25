from flask import Blueprint, render_template, session, redirect, url_for
from models import Sale
from functools import wraps
from sqlalchemy import func

reports = Blueprint("reports", __name__)

def admin_required(func_view):
    @wraps(func_view)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("auth.login"))

        if session.get("role") != "admin":
            return "Access Denied! Admin Only.", 403

        return func_view(*args, **kwargs)

    return wrapper


@reports.route("/reports/daily")
@admin_required
def daily_report():

    daily_sales = (
        Sale.query
        .with_entities(
            Sale.sale_date,
            func.count(Sale.sale_id).label("total_bills"),
            func.sum(Sale.total_amount).label("total_revenue")
        )
        .group_by(Sale.sale_date)
        .order_by(Sale.sale_date.desc())
        .all()
    )

    return render_template(
        "daily_report.html",
        daily_sales=daily_sales
    )
