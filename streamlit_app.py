
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="GreenLeaf | Business Intelligence",
    page_icon="🌿",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #f5f8f4;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
h1, h2, h3 {
    color: #183d2b;
}
.metric-card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e3ebe3;
    box-shadow: 0 3px 12px rgba(20,60,35,0.05);
}
.metric-label {
    color: #718078;
    font-size: 14px;
}
.metric-value {
    color: #183d2b;
    font-size: 27px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATABASE CONNECTION ----------------
DB_PATH = Path(__file__).resolve().parent / "instance" / "greenleaf.db"

if not DB_PATH.exists():
    st.error("Database file not found. Please check the SQLite database location.")
    st.stop()

@st.cache_data(ttl=60)
def load_data():
    connection = sqlite3.connect(str(DB_PATH))

    products = pd.read_sql_query("SELECT * FROM products", connection)
    sales = pd.read_sql_query("SELECT * FROM sales", connection)
    sale_items = pd.read_sql_query("SELECT * FROM sale_items", connection)
    suppliers = pd.read_sql_query("SELECT * FROM suppliers", connection)

    connection.close()

    return products, sales, sale_items, suppliers


products, sales, sale_items, suppliers = load_data()


# ---------------- DATA PREPARATION ----------------
sales["sale_date"] = pd.to_datetime(sales["sale_date"], errors="coerce")
sales["total_amount"] = pd.to_numeric(sales["total_amount"], errors="coerce").fillna(0)

products["unit_price"] = pd.to_numeric(products["unit_price"], errors="coerce").fillna(0)
products["stock_qty"] = pd.to_numeric(products["stock_qty"], errors="coerce").fillna(0)

sale_items["quantity"] = pd.to_numeric(sale_items["quantity"], errors="coerce").fillna(0)
sale_items["price"] = pd.to_numeric(sale_items["price"], errors="coerce").fillna(0)


# ---------------- SIDEBAR ----------------
st.sidebar.markdown("# 🌿 GreenLeaf")
st.sidebar.caption("Business Intelligence Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Sales Intelligence",
        "Inventory Intelligence",
        "Product Performance"
    ]
)

st.sidebar.divider()
st.sidebar.caption("GreenLeaf Grocers | Analytics Dashboard")


# ---------------- HEADER ----------------
st.title("🌿 GreenLeaf Grocers")
st.caption("INVENTORY & SALES BUSINESS INTELLIGENCE")
st.divider()


# ---------------- EXECUTIVE OVERVIEW ----------------
if page == "Executive Overview":

    st.subheader("Executive Overview")
    st.write("A real-time snapshot of store performance.")

    total_revenue = sales["total_amount"].sum()
    total_bills = len(sales)
    total_products = len(products)
    total_suppliers = len(suppliers)

    low_stock = products[
        products["stock_qty"] <= products["reorder_level"]
    ]

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        (c1, "Total Revenue", f"₹{total_revenue:,.2f}"),
        (c2, "Total Bills", f"{total_bills:,}"),
        (c3, "Products", f"{total_products:,}"),
        (c4, "Suppliers", f"{total_suppliers:,}")
    ]

    for col, label, value in metrics:
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.markdown("### Revenue Trend")

        daily_sales = (
            sales.dropna(subset=["sale_date"])
            .groupby("sale_date", as_index=False)["total_amount"]
            .sum()
        )

        if not daily_sales.empty:
            fig = px.line(
                daily_sales,
                x="sale_date",
                y="total_amount",
                markers=True,
                title="Daily Revenue"
            )
            fig.update_traces(line_color="#27834b")
            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                xaxis_title="Date",
                yaxis_title="Revenue (₹)"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No sales data available.")

    with right:
        st.markdown("### Category Distribution")

        category_data = products.groupby("category").size().reset_index(name="products")

        if not category_data.empty:
            fig = px.pie(
                category_data,
                names="category",
                values="products",
                hole=0.55
            )
            fig.update_layout(paper_bgcolor="white")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No product categories available.")

    st.markdown("### Inventory Alerts")

    if not low_stock.empty:
        st.warning(f"{len(low_stock)} products need stock replenishment.")
        st.dataframe(
            low_stock[["name", "category", "stock_qty", "reorder_level"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("All products are above their reorder levels.")


# ---------------- SALES INTELLIGENCE ----------------
elif page == "Sales Intelligence":

    st.subheader("Sales Intelligence")

    valid_dates = sales["sale_date"].dropna()

    if valid_dates.empty:
        st.info("No sales records available.")
    else:
        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()

        date_range = st.date_input(
            "Select Sales Period",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if isinstance(date_range, tuple) and len(date_range) == 2:
            start_date, end_date = date_range

            filtered = sales[
                sales["sale_date"].dt.date.between(start_date, end_date)
            ]

            a, b, c = st.columns(3)
            a.metric("Revenue", f"₹{filtered['total_amount'].sum():,.2f}")
            b.metric("Total Bills", len(filtered))
            c.metric(
                "Average Bill Value",
                f"₹{filtered['total_amount'].mean():,.2f}"
                if not filtered.empty else "₹0.00"
            )

            trend = (
                filtered.groupby("sale_date", as_index=False)["total_amount"]
                .sum()
            )

            if not trend.empty:
                fig = px.area(
                    trend,
                    x="sale_date",
                    y="total_amount",
                    title="Revenue Over Selected Period"
                )
                fig.update_traces(line_color="#27834b")
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("### Sales Records")
            st.dataframe(filtered, use_container_width=True, hide_index=True)


# ---------------- INVENTORY INTELLIGENCE ----------------
elif page == "Inventory Intelligence":

    st.subheader("Inventory Intelligence")

    low_stock = products[
        products["stock_qty"] <= products["reorder_level"]
    ]

    inventory_value = (
        products["stock_qty"] * products["unit_price"]
    ).sum()

    a, b, c = st.columns(3)
    a.metric("Total Products", len(products))
    b.metric("Low Stock Products", len(low_stock))
    c.metric("Inventory Value", f"₹{inventory_value:,.2f}")

    st.divider()

    st.markdown("### Stock by Category")

    stock_category = (
        products.groupby("category", as_index=False)["stock_qty"].sum()
    )

    if not stock_category.empty:
        fig = px.bar(
            stock_category,
            x="category",
            y="stock_qty",
            color="category",
            title="Available Stock by Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Low Stock Products")

    if not low_stock.empty:
        st.dataframe(
            low_stock[["name", "category", "stock_qty", "reorder_level"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No low-stock products.")

    st.markdown("### Expiry Monitoring")

    if "expiry_date" in products.columns:
        products["expiry_date"] = pd.to_datetime(
            products["expiry_date"], errors="coerce"
        )

        today = pd.Timestamp.today().normalize()

        expiring = products[
            products["expiry_date"].notna()
            & (products["expiry_date"] <= today + pd.Timedelta(days=30))
        ]

        if not expiring.empty:
            st.dataframe(
                expiring[["name", "category", "stock_qty", "expiry_date"]],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success("No products expiring within 30 days.")


# ---------------- PRODUCT PERFORMANCE ----------------
elif page == "Product Performance":

    st.subheader("Product Performance")

    if not sale_items.empty:

        performance = (
            sale_items.groupby("product_id", as_index=False)
            .agg(
                units_sold=("quantity", "sum"),
                revenue=("price", lambda x: 0)
            )
        )

        item_revenue = sale_items.copy()
        item_revenue["revenue"] = item_revenue["quantity"] * item_revenue["price"]

        performance = (
            item_revenue.groupby("product_id", as_index=False)
            .agg(
                units_sold=("quantity", "sum"),
                revenue=("revenue", "sum")
            )
        )

        performance = performance.merge(
            products[["product_id", "name", "category"]],
            on="product_id",
            how="left"
        )

        performance = performance.sort_values(
            "units_sold", ascending=False
        )

        st.markdown("### Top Selling Products")

        fig = px.bar(
            performance.head(10).sort_values("units_sold"),
            x="units_sold",
            y="name",
            orientation="h",
            color="units_sold",
            title="Top 10 Products by Units Sold"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Product Revenue Analysis")

        revenue_fig = px.bar(
            performance.sort_values("revenue", ascending=False).head(10),
            x="name",
            y="revenue",
            title="Top 10 Products by Revenue"
        )
        st.plotly_chart(revenue_fig, use_container_width=True)

        st.dataframe(performance, use_container_width=True, hide_index=True)

    else:
        st.info("No product sales data available.")

st.divider()
st.caption("GreenLeaf Grocers | Business Intelligence & Analytics")
