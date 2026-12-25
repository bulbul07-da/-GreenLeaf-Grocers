# 🌿 GreenLeaf Grocers

### Inventory & Sales Management System with Business Intelligence Dashboard

GreenLeaf Grocers is a comprehensive grocery store management solution built using Python and Flask, integrated with an interactive Streamlit analytics dashboard.

The system helps manage products, inventory, suppliers, billing, sales reports, and business performance through interactive visualizations and data-driven insights.

## 🚀 Live Dashboard

**Live Demo:** https://greenleaf-grocers-dashboard.streamlit.app/

**GitHub Repository:** https://github.com/bulbul07-da/-GreenLeaf-Grocers

## ✨ Key Features

### 1. Inventory Management
- Product Management (Add, Edit, Delete, Search)
- Stock Management
- Low Stock Alerts
- Near-Expiry and Expired Product Tracking
- Supplier Management
- CSV Import and Export
- Slow-Moving Products Analysis

### 2. Billing & Sales Management
- Admin and Cashier Login
- Role-Based Access Control
- Billing System
- Automatic Stock Deduction
- Printable Customer Receipts
- Daily and Monthly Sales Reports
- Category-Wise Sales Reports
- Top 10 Selling Products

### 3. Business Analytics Dashboard
- Executive Overview
- Revenue Trend Analysis
- Category Distribution
- Sales Intelligence
- Inventory Intelligence
- Product Performance Analysis
- KPI Monitoring
- Interactive Charts and Filters

## 📊 Dashboard Preview

The GreenLeaf Grocers dashboard features a premium dark emerald interface with interactive business analytics and visual reports.

![GreenLeaf Grocers Dashboard](screenshots/dashboard-overview.png)

**Explore the Live Dashboard:**  
https://greenleaf-grocers-dashboard.streamlit.app/

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Application Framework |
| Flask-SQLAlchemy | Database ORM |
| SQLite | Database Management |
| Streamlit | Interactive Analytics Dashboard |
| Pandas | Data Processing |
| Plotly | Data Visualization |
| HTML & CSS | Frontend Design |
| JavaScript | Interactive Functionality |
| Chart.js | Analytics Charts |

## 📂 Project Structure

```text
GreenLeaf-Grocers/
│
├── app.py
├── database.py
├── seed_data.py
├── streamlit_app.py
├── requirements.txt
│
├── .streamlit/
│   └── config.toml
│
├── instance/
│   └── greenleaf.db
│
├── models/
├── routes/
├── templates/
│
├── screenshots/
│   └── dashboard-overview.png
│
├── tests/
│   └── test_app.py
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/bulbul07-da/-GreenLeaf-Grocers.git
```

### 2. Navigate to Project

```bash
cd -GreenLeaf-Grocers
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Flask Application

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:5000
```

### 7. Run Streamlit Dashboard

```bash
streamlit run streamlit_app.py
```

## 🧪 Testing

The project includes automated unit tests.

Run:

```bash
python -m unittest discover -s tests -v
```

**Test Status:** 10/10 tests passed in the local test run.

## 🗄️ Database

The project uses SQLite and Flask-SQLAlchemy to manage:

- Users
- Products
- Suppliers
- Sales
- Sale Items

The Streamlit dashboard reads project data to generate business insights and visual reports.

The deployed dashboard currently uses sample project data.

## 🎯 Project Objectives

- Simplify grocery store operations.
- Improve inventory monitoring.
- Automate billing and stock updates.
- Track sales and revenue performance.
- Generate meaningful business insights.
- Support data-driven decision-making.

## 👩‍💻 Developer

**GreenLeaf Grocers – Inventory & Sales Management System**

Developed using Python, Flask, SQLite, Streamlit, Pandas, and Plotly.
