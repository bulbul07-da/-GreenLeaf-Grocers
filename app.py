
from flask import Flask, redirect, url_for, session, render_template
from database import init_db, db
from models import User
from routes.auth import auth
from routes.products import products
from routes.billing import billing
from routes.reports import reports
from routes.monthly_report import monthly_report
from routes.top_products import top_products
from routes.category_report import category_report
from werkzeug.security import generate_password_hash
from routes.inventory_summary import inventory_summary
from routes.analytics import analytics
from routes.csv_routes import csv_routes
from routes.suppliers import suppliers
from routes.slow_moving import slow_moving
from routes.kpi import kpi
from routes.date_filter import date_filter

app = Flask(__name__)

# Secret key for session security
app.config["SECRET_KEY"] = "greenleaf-dev-secret-change-later"

# Initialize database
init_db(app)

# Register authentication routes
app.register_blueprint(auth)
app.register_blueprint(products)
app.register_blueprint(billing)
app.register_blueprint(reports)
app.register_blueprint(monthly_report)
app.register_blueprint(top_products)
app.register_blueprint(category_report)
app.register_blueprint(inventory_summary)
app.register_blueprint(analytics)
app.register_blueprint(csv_routes)
app.register_blueprint(suppliers)
app.register_blueprint(slow_moving)
app.register_blueprint(kpi)
app.register_blueprint(date_filter)

# Create default admin account
with app.app_context():

    admin = User.query.filter_by(username="admin").first()

    if not admin:
        admin = User(
            username="admin",
            password_hash=generate_password_hash("Admin@123"),
            role="admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Default Admin Account Created!")
        
    # Create default cashier account
    cashier = User.query.filter_by(username="cashier").first()

    if not cashier:
        cashier = User(
            username="cashier",
            password_hash=generate_password_hash("Cashier@123"),
            role="cashier"
        )

        db.session.add(cashier)
        db.session.commit()

        print("Default Cashier Account Created!")



# Home page
@app.route("/")
def home():
    return redirect(url_for("auth.login"))


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    return render_template(
        "dashboard.html",
        username=session["username"],
        role=session["role"]
    )


if __name__ == "__main__":
    app.run(debug=True)

