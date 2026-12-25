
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

# ---------------- PREMIUM DARK THEME ----------------
st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 85% 5%, rgba(18, 90, 53, 0.28), transparent 28%),
        radial-gradient(circle at 5% 90%, rgba(12, 65, 39, 0.18), transparent 30%),
        #070b09;
    color: #f2f7f3;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #f4fff7 !important;
    font-weight: 700;
}

p, label, span {
    color: #c1d0c6;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a15, #070b09);
    border-right: 1px solid #1e4933;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    color: #50ed91 !important;
}

.metric-card {
    background: linear-gradient(145deg, #17251d, #0c130f);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #24633f;
    box-shadow: 0 0 18px rgba(39, 220, 112, 0.10);
    transition: 0.3s ease;
}

.metric-card:hover {
    border-color: #45f28b;
    box-shadow: 0 0 25px rgba(39, 220, 112, 0.25);
    transform: translateY(-3px);
}

.metric-label {
    color: #91aa99;
    font-size: 14px;
}

.metric-value {
    color: #53f394;
    font-size: 27px;
    font-weight: 800;
    text-shadow: 0 0 12px rgba(83, 243, 148, 0.25);
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #17251d, #0c130f);
    border: 1px solid #24583a;
    padding: 16px;
    border-radius: 14px;
    box-shadow: 0 0 15px rgba(39, 220, 112, 0.08);
}

[data-testid="stMetricValue"] {
    color: #53f394;
}

[data-testid="stMetricLabel"] {
    color: #a9c1b1;
}

.stButton > button {
    background: linear-gradient(90deg, #147a43, #20b965);
    color: white;
    border: 1px solid #35d879;
    border-radius: 9px;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #20a85c, #35e982);
    color: #061109;
    border-color: #65ffa5;
}

hr {
    border-color: #244332;
}

[data-testid="stDataFrame"] {
    border: 1px solid #24583a;
    border-radius: 12px;
}

[data-testid="stAlert"] {
    background: #111d16;
    border: 1px solid #24583a;
    border-radius: 12px;
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    background-color: #111d16;
    border-color: #24583a;
}
</style>
""", unsafe_allow_html=True)


# ---------------- CHART THEME ----------------
def apply_dark_chart_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(13,23,17,0.85)",
        font=dict(color="#dcebe1", family="Arial"),
        title_font=dict(color="#f4fff7", size=18),
        legend_title_font=dict(color="#c1d0c6"),
        margin=dict(l=20, r=20, t=55, b=20),
        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(130,170,145,0.13)",
            zerolinecolor="rgba(130,170,145,0.2)"
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(130,170,145,0.13)",
            zerolinecolor="rgba(130,170,145,0.2)"
        )
    )
    return fig


# ---------------- DATABASE CONNECTION ----------------
DB_PATH = Path(__file__).resolve().parent / "instance" / "greenleaf.db"

if not DB_PATH.exists():
    st.error(
        "Database file not found. Please check the SQLite database location. "
        f"Expected location: {DB_PATH}"
    )
    st.stop()


@st.cache_data(ttl=60)
def load_data():
    with sqlite3.connect(str(DB_PATH)) as connection:
        products = pd.read_sql_query("SELECT * FROM products", connection)
        sales = pd.read_sql_query("SELECT * FROM sales", connection)
        sale_items = pd.read_sql_query("SELECT * FROM sale_items", connection)
        suppliers = pd.read_sql_query("SELECT * FROM suppliers", connection)

    return products, sales, sale_items, suppliers


products, sales, sale_items, suppliers = load_data()


# ---------------- DATA PREPARATION ----------------
sales["sale_date"] = pd.to_datetime(
    sales["sale_date"], errors="coerce"
)
sales["total_amount"] = pd.to_numeric(
    sales["total_amount"], errors="coerce"
).fillna(0)

products["unit_price"] = pd.to_numeric(
    products["unit_price"], errors="coerce"
).fillna(0)
products["stock_qty"] = pd.to_numeric(
    products["stock_qty"], errors="coerce"
).fillna(0)
products["reorder_level"] = pd.to_numeric(
    products["reorder_level"], errors="coerce"
).fillna(0)

sale_items["quantity"] = pd.to_numeric(
    sale_items["quantity"], errors="coerce"
).fillna(0)
sale_items["price"] = pd.to_numeric(
    sale_items["price"], errors="coerce"
).fillna(0)


# ---------------- SIDEBAR ----------------
st.sidebar.markdown("# 🌿 GreenLeaf")
st.sidebar.caption("BUSINESS INTELLIGENCE PLATFORM")
st.sidebar.divider()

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
st.sidebar.caption("GreenLeaf Grocers")
st.sidebar.caption("Inventory & Sales Analytics")


# ---------------- HEADER ----------------
st.title("🌿 GreenLeaf Grocers")
st.caption("INVENTORY & SALES BUSINESS INTELLIGENCE")
st.divider()


# ---------------- EXECUTIVE OVERVIEW ----------------
if page == "Executive Overview":

    st.subheader("Executive Overview")
    st.write("A data-driven snapshot of store performance.")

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

    # Revenue Trend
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

            fig.update_traces(
                line_color="#42e889",
                line_width=3,
                marker=dict(color="#8affb5", size=7)
            )

            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="Revenue (₹)"
            )

            st.plotly_chart(
                apply_dark_chart_theme(fig),
                use_container_width=True
            )
        else:
            st.info("No sales data available.")

    # Category Distribution
    with right:
        st.markdown("### Category Distribution")

        category_data = (
            products.groupby("category")
            .size()
            .reset_index(name="products")
        )

        if not category_data.empty:
            fig = px.pie(
                category_data,
                names="category",
                values="products",
                hole=0.58,
                title="Products by Category",
                color_discrete_sequence=[
                    "#35d879",
                    "#1f9d59",
                    "#8affb5",
                    "#477b5c",
                    "#b3f5c9",
                    "#17633b"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
                marker=dict(
                    line=dict(color="#0a100c", width=2)
                )
            )

            st.plotly_chart(
                apply_dark_chart_theme(fig),
                use_container_width=True
            )
        else:
            st.info("No product categories available.")

    # Inventory Alerts
    st.markdown("### Inventory Alerts")

    if not low_stock.empty:
        st.warning(
            f"{len(low_stock)} products need stock replenishment."
        )

        st.dataframe(
            low_stock[
                ["name", "category", "stock_qty", "reorder_level"]
            ],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("All products are above their reorder levels.")


# ---------------- SALES INTELLIGENCE ----------------
elif page == "Sales Intelligence":

    st.subheader("Sales Intelligence")
    st.caption(
        "Track revenue and billing performance across a selected period."
    )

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
                sales["sale_date"].dt.date.between(
                    start_date, end_date
                )
            ]

            a, b, c = st.columns(3)

            a.metric(
                "Revenue",
                f"₹{filtered['total_amount'].sum():,.2f}"
            )

            b.metric(
                "Total Bills",
                f"{len(filtered):,}"
            )

            c.metric(
                "Average Bill Value",
                f"₹{filtered['total_amount'].mean():,.2f}"
                if not filtered.empty else "₹0.00"
            )

            trend = (
                filtered.groupby(
                    "sale_date", as_index=False
                )["total_amount"].sum()
            )

            if not trend.empty:

                fig = px.area(
                    trend,
                    x="sale_date",
                    y="total_amount",
                    title="Revenue Over Selected Period"
                )

                fig.update_traces(
                    line_color="#42e889",
                    fillcolor="rgba(53,216,121,0.18)"
                )

                fig.update_layout(
                    xaxis_title="Date",
                    yaxis_title="Revenue (₹)"
                )

                st.plotly_chart(
                    apply_dark_chart_theme(fig),
                    use_container_width=True
                )

            st.markdown("### Sales Records")

            st.dataframe(
                filtered.sort_values(
                    "sale_date", ascending=False
                ),
                use_container_width=True,
                hide_index=True
            )


# ---------------- INVENTORY INTELLIGENCE ----------------
elif page == "Inventory Intelligence":

    st.subheader("Inventory Intelligence")
    st.caption(
        "Monitor stock levels, inventory value and expiry risk."
    )

    low_stock = products[
        products["stock_qty"] <= products["reorder_level"]
    ]

    inventory_value = (
        products["stock_qty"] * products["unit_price"]
    ).sum()

    a, b, c = st.columns(3)

    a.metric("Total Products", f"{len(products):,}")
    b.metric("Low Stock Products", f"{len(low_stock):,}")
    c.metric("Inventory Value", f"₹{inventory_value:,.2f}")

    st.divider()

    st.markdown("### Stock by Category")

    stock_category = (
        products.groupby(
            "category", as_index=False
        )["stock_qty"].sum()
    )

    if not stock_category.empty:

        fig = px.bar(
            stock_category,
            x="category",
            y="stock_qty",
            color="category",
            title="Available Stock by Category",
            color_discrete_sequence=[
                "#35d879",
                "#1f9d59",
                "#8affb5",
                "#477b5c",
                "#b3f5c9",
                "#17633b"
            ]
        )

        fig.update_layout(
            xaxis_title="Category",
            yaxis_title="Available Units",
            showlegend=False
        )

        st.plotly_chart(
            apply_dark_chart_theme(fig),
            use_container_width=True
        )

    st.markdown("### Low Stock Products")

    if not low_stock.empty:

        st.dataframe(
            low_stock[
                ["name", "category", "stock_qty", "reorder_level"]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("No low-stock products.")

    # Expiry Monitoring
    st.markdown("### Expiry Monitoring")

    if "expiry_date" in products.columns:

        products["expiry_date"] = pd.to_datetime(
            products["expiry_date"],
            errors="coerce"
        )

        today = pd.Timestamp.today().normalize()

        expiring = products[
            products["expiry_date"].notna()
            & (
                products["expiry_date"]
                <= today + pd.Timedelta(days=30)
            )
        ].copy()

        if not expiring.empty:

            expiring["Expiry Status"] = expiring[
                "expiry_date"
            ].apply(
                lambda date: (
                    "Expired" if date < today
                    else "Expiring Soon"
                )
            )

            st.dataframe(
                expiring[
                    [
                        "name",
                        "category",
                        "stock_qty",
                        "expiry_date",
                        "Expiry Status"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.success(
                "No products expiring within 30 days."
            )


# ---------------- PRODUCT PERFORMANCE ----------------
elif page == "Product Performance":

    st.subheader("Product Performance")
    st.caption(
        "Identify best-selling products and revenue contributors."
    )

    if not sale_items.empty:

        item_revenue = sale_items.copy()

        item_revenue["revenue"] = (
            item_revenue["quantity"]
            * item_revenue["price"]
        )

        performance = (
            item_revenue.groupby(
                "product_id", as_index=False
            )
            .agg(
                units_sold=("quantity", "sum"),
                revenue=("revenue", "sum")
            )
        )

        performance = performance.merge(
            products[
                ["product_id", "name", "category"]
            ],
            on="product_id",
            how="left"
        )

        performance = performance.sort_values(
            "units_sold",
            ascending=False
        )

        # Top Selling Products
        st.markdown("### Top Selling Products")

        top_units = performance.head(10).sort_values(
            "units_sold"
        )

        fig = px.bar(
            top_units,
            x="units_sold",
            y="name",
            orientation="h",
            color="units_sold",
            title="Top 10 Products by Units Sold",
            color_continuous_scale=[
                "#17633b",
                "#35d879",
                "#a6ffc5"
            ]
        )

        fig.update_layout(
            xaxis_title="Units Sold",
            yaxis_title="Product",
            coloraxis_showscale=False
        )

        st.plotly_chart(
            apply_dark_chart_theme(fig),
            use_container_width=True
        )

        # Product Revenue
        st.markdown("### Product Revenue Analysis")

        top_revenue = performance.sort_values(
            "revenue",
            ascending=False
        ).head(10)

        revenue_fig = px.bar(
            top_revenue,
            x="name",
            y="revenue",
            title="Top 10 Products by Revenue",
            color="revenue",
            color_continuous_scale=[
                "#17633b",
                "#35d879",
                "#a6ffc5"
            ]
        )

        revenue_fig.update_layout(
            xaxis_title="Product",
            yaxis_title="Revenue (₹)",
            coloraxis_showscale=False
        )

        st.plotly_chart(
            apply_dark_chart_theme(revenue_fig),
            use_container_width=True
        )

        st.markdown("### Product Performance Details")

        st.dataframe(
            performance,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No product sales data available.")


# ---------------- FOOTER ----------------
st.divider()

st.caption(
    "GreenLeaf Grocers  |  Business Intelligence & Analytics"
)
