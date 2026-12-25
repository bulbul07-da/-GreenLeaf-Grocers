
import csv
import io
from datetime import datetime

from flask import Blueprint, request, redirect, url_for, flash, Response
from database import db
from models import Product
from routes.products import admin_required

csv_routes = Blueprint("csv_routes", __name__)


# Export products to CSV
@csv_routes.route("/products/export-csv")
@admin_required
def export_products():

    products = Product.query.order_by(Product.name).all()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "name",
        "category",
        "unit_price",
        "stock_qty",
        "reorder_level",
        "expiry_date"
    ])

    for product in products:
        writer.writerow([
            product.name,
            product.category,
            product.unit_price,
            product.stock_qty,
            product.reorder_level,
            product.expiry_date or ""
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=greenleaf_products.csv"
        }
    )

# Import products from CSV
@csv_routes.route("/products/import-csv", methods=["POST"])
@admin_required
def import_products():

    file = request.files.get("file")

    if not file or not file.filename.lower().endswith(".csv"):
        flash("Please select a valid CSV file!", "danger")
        return redirect(url_for("products.product_list"))

    try:
        stream = io.StringIO(
            file.stream.read().decode("utf-8-sig")
        )

        reader = csv.DictReader(stream)

        required_columns = {
            "name", "category", "unit_price",
            "stock_qty", "reorder_level", "expiry_date"
        }

        if not reader.fieldnames or not required_columns.issubset(
            set(reader.fieldnames)
        ):
            raise ValueError("CSV columns are missing or incorrect.")

        imported = 0

        for row in reader:
            name = (row.get("name") or "").strip()
            category = (row.get("category") or "").strip()

            if not name or not category:
                raise ValueError("Product name and category are required.")

            unit_price = float(row["unit_price"])
            stock_qty = int(row["stock_qty"])
            reorder_level = int(row["reorder_level"])

            expiry_text = (row.get("expiry_date") or "").strip()
            expiry_date = (
                datetime.strptime(expiry_text, "%Y-%m-%d").date()
                if expiry_text else None
            )

            if unit_price <= 0 or stock_qty < 0 or reorder_level < 0:
                raise ValueError("Invalid price or stock values.")

            existing = Product.query.filter_by(name=name).first()

            if existing:
                raise ValueError(f"Product already exists: {name}")

            product = Product(
                name=name,
                category=category,
                unit_price=unit_price,
                stock_qty=stock_qty,
                reorder_level=reorder_level,
                expiry_date=expiry_date
            )

            db.session.add(product)
            imported += 1

        if imported == 0:
            raise ValueError("CSV file contains no products.")

        db.session.commit()

        flash(f"{imported} products imported successfully!", "success")

    except Exception as error:
        db.session.rollback()
        flash(f"CSV import failed: {error}", "danger")

    return redirect(url_for("products.product_list"))
