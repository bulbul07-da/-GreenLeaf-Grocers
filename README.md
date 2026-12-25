
# 🌿 GreenLeaf Grocers

### Inventory & Sales Management System

GreenLeaf Grocers is a Flask-based web application designed to manage grocery store operations, inventory, billing, sales reports, and business analytics.

## 🚀 Features

- Admin and Cashier Login
- Role-Based Access Control
- Product Management (Add, Edit, Delete, Search)
- Inventory and Stock Management
- Low Stock and Near-Expiry Alerts
- Expired Products Report
- Billing System with Automatic Stock Deduction
- Printable Customer Receipts
- Daily and Monthly Sales Reports
- Top 10 Selling Products Report
- Category-Wise Sales Report
- Inventory Summary Dashboard
- Analytics Dashboard with Charts
- CSV Import and Export
- Supplier Management
- Slow-Moving Products Report
- KPI Dashboard
- Date-Range Sales Report

## 🛠️ Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- JavaScript
- Chart.js

## 📂 Project Structure

```text
GreenLeaf-Grocers/
│
├── app.py
├── database.py
├── seed_data.py
├── models/
├── routes/
├── templates/
├── tests/
│   └── test_app.py
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔐 Default Login Credentials

**Admin**
- Username: admin
- Password: Admin@123

**Cashier**
- Username: cashier
- Password: Cashier@123

Change default credentials before any real-world deployment.

## 🧪 Running Tests

Run the following command in the terminal:

```bash
python -m unittest discover -s tests -v
```

## 📊 Database

The application uses SQLite with Flask-SQLAlchemy for storing users, products, suppliers, sales, and billing information.

## 👩‍💻 Project

**GreenLeaf Grocers – Inventory & Sales Management System**

