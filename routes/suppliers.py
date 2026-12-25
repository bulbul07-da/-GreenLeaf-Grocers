from flask import Blueprint, render_template, request, redirect, url_for, flash
from database import db
from models import Supplier
from routes.products import admin_required

suppliers = Blueprint("suppliers", __name__)


# View all suppliers
@suppliers.route("/suppliers")
@admin_required
def supplier_list():

    all_suppliers = Supplier.query.order_by(Supplier.name).all()

    return render_template(
        "suppliers.html",
        suppliers=all_suppliers
    )


# Add supplier
@suppliers.route("/suppliers/add", methods=["GET", "POST"])
@admin_required
def add_supplier():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name:
            flash("Supplier name is required!", "danger")
            return redirect(url_for("suppliers.add_supplier"))

        supplier = Supplier(
            name=name,
            phone=phone,
            email=email
        )

        db.session.add(supplier)
        db.session.commit()

        flash("Supplier added successfully!", "success")

        return redirect(url_for("suppliers.supplier_list"))

    return render_template("add_supplier.html")


# Edit supplier
@suppliers.route("/suppliers/edit/<int:supplier_id>", methods=["GET", "POST"])
@admin_required
def edit_supplier(supplier_id):

    supplier = Supplier.query.get_or_404(supplier_id)

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name:
            flash("Supplier name is required!", "danger")
            return redirect(
                url_for("suppliers.edit_supplier", supplier_id=supplier_id)
            )

        supplier.name = name
        supplier.phone = phone
        supplier.email = email

        db.session.commit()

        flash("Supplier updated successfully!", "success")

        return redirect(url_for("suppliers.supplier_list"))

    return render_template("edit_supplier.html", supplier=supplier)


# Delete supplier
@suppliers.route("/suppliers/delete/<int:supplier_id>", methods=["POST"])
@admin_required
def delete_supplier(supplier_id):

    supplier = Supplier.query.get_or_404(supplier_id)

    db.session.delete(supplier)
    db.session.commit()

    flash("Supplier deleted successfully!", "success")

    return redirect(url_for("suppliers.supplier_list"))
