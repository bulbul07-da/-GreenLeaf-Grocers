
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
        radial-gradient(ellipse at top right, #123b2c 0%, transparent 45%),
        linear-gradient(135deg, #050807, #0b1510 55%, #07100b);
    color: #e8f5ed;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3, h4, p, label,
[data-testid="stMarkdownContainer"] {
    color: #e8f5ed;
}

h1 {
    font-weight: 800;
    letter-spacing: -1px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #09150f, #050a07);
    border-right: 1px solid #1d7047;
}

[data-testid="stSidebar"] * {
    color: #d9f5e3 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #14271e, #0b1510);
    border: 1px solid #236b45;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 0 18px rgba(0,255,128,0.10);
}

[data-testid="stMetricLabel"] {
    color: #91b7a0 !important;
}

[data-testid="stMetricValue"] {
    color: #5cff9b !important;
    font-weight: 800;
}

.metric-card {
    background: linear-gradient(145deg, #14271e, #0b1510);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #1d7047;
    box-shadow: 0 0 18px rgba(0,255,128,0.12);
    min-height: 110px;
}

.metric-label {
    color: #91b7a0;
    font-size: 14px;
}

.metric-value {
    color: #5cff9b;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #24583b;
    border-radius: 12px;
    overflow: hidden;
}

.stTextInput input,
.stDateInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #102219 !important;
    color: #e8f5ed !important;
    border-color: #236b45 !important;
}

.stButton button {
    background: linear-gradient(90deg, #087b43, #19b765);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
}

.stButton button:hover {
    background: #20c875;
    color: white;
    border: none;
}

hr {
    border-color: #24583b;
}

.stAlert {
    background: #102219;
    border: 1px solid #236b45;
    border-radius: 12px;
}

[data-testid="stPlotlyChart"] {
    background: #0b1510;
    border: 1px solid #1d4931;
    border-radius: 14px;
    padding: 8px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATABASE CONNECTION ----------------
base_dir = Path(__file__).resolve().parent

possible_paths = [
    base_dir / "instance" / "greenleaf.db",
    base_dir / "greenleaf.db"
]

DB_PATH = next(
    (path for path in possible_paths if path.exists()),
    None
)

if DB_PATH is None:
    st.error("Database file not found.")
    st.write("Checked locations:")
    for path in possible_paths:
        st.code(str(path))
    st.stop()


@st.cache_data(ttl=60)
def load_data():
    connection = sqlite3.connect(str(DB_PATH))

    try:
        products = pd.read_sql_query(
            "SELECT * FROM products", connection
        )
        sales = pd.read_sql_query(
            "SELECT * FROM sales", connection
        )
        sale_items = pd.read_sql_query(
            "SELECT * FROM sale_items", connection
        )
        suppliers = pd.read_sql_query(
            "SELECT * FROM suppliers", connection
        )
    finally:
        connection.close()

    return products, sales, sale_items, suppliers


try:
    products, sales, sale_items, suppliers = load_data()
except Exception as error:
    st.error(f"Database loading error: {error}")
    st.stop()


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


# ---------------- CHART THEME ----------------
def apply_dark_chart_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1510",
        plot_bgcolor="#0b1510",
        font=dict(
            color="#e8f5ed",
            family="Arial"
        ),
        title_font=dict(
            color="#5cff9b",
            size=18
        ),
        legend=dict(
            font=dict(color="#d9f5e3")
        ),
        margin=dict(l=30, r=30, t=60, b=30),
        xaxis=dict(
            gridcolor="#263d30",
            zerolinecolor="#263d30"
        ),
        yaxis=dict(
            gridcolor="#263d30",
            zerolinecolor="#263d30"
        )
    )
    return fig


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
st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.success("Database Connected")
st.sidebar.caption("GreenLeaf Grocers | Analytics")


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
        (c1, "TOTAL REVENUE", f"₹{total_revenue:,.2f}"),
        (c2, "TOTAL BILLS", f"{total_bills:,}"),
        (c3, "TOTAL PRODUCTS", f"{total_products:,}"),
        (c4, "SUPPLIERS", f"{total_suppliers:,}")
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

            fig.update_traces(
                line_color="#35e88b",
                marker_color="#5cff9b",
                line_width=3
            )

            fig = apply_dark_chart_theme(fig)
            fig.update_layout(
                xaxis_title="Date",
                yaxis_title="Revenue (₹)"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No sales data available.")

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
                    "#19b765", "#5cff9b", "#087b43",
                    "#7ac99a", "#315d43", "#a1e8b7"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            fig = apply_dark_chart_theme(fig)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No product categories available.")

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
    st.write("Analyze revenue and billing performance over time.")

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
                "Total Revenue",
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

            st.divider()

            trend = (
                filtered.groupby("sale_date", as_index=False)
                ["total_amount"].sum()
            )

            if not trend.empty:
                fig = px.area(
                    trend,
                    x="sale_date",
                    y="total_amount",
                    title="Revenue Over Selected Period"
                )

                fig.update_traces(
                    line_color="#35e88b",
                    fillcolor="rgba(25,183,101,0.20)"
                )

                fig = apply_dark_chart_theme(fig)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.markdown("### Sales Records")

            st.dataframe(
                filtered,
                use_container_width=True,
                hide_index=True
            )


# ---------------- INVENTORY INTELLIGENCE ----------------
elif page == "Inventory Intelligence":

    st.subheader("Inventory Intelligence")
    st.write("Monitor stock levels and inventory health.")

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
        products.groupby("category", as_index=False)
        ["stock_qty"].sum()
    )

    if not stock_category.empty:
        fig = px.bar(
            stock_category,
            x="category",
            y="stock_qty",
            color="category",
            title="Available Stock by Category",
            color_discrete_sequence=[
                "#19b765", "#5cff9b", "#087b43",
                "#7ac99a", "#315d43"
            ]
        )

        fig = apply_dark_chart_theme(fig)
        fig.update_layout(showlegend=False)

        st.plotly_chart(
            fig,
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

    st.divider()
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
        ].sort_values("expiry_date")

        if not expiring.empty:
            st.dataframe(
                expiring[
                    ["name", "category", "stock_qty", "expiry_date"]
                ],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success("No products expiring within 30 days.")


# ---------------- PRODUCT PERFORMANCE ----------------
elif page == "Product Performance":

    st.subheader("Product Performance")
    st.write("Discover your best-selling products and revenue drivers.")

    if not sale_items.empty:

        item_revenue = sale_items.copy()

        item_revenue["revenue"] = (
            item_revenue["quantity"] * item_revenue["price"]
        )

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
            "units_sold",
            ascending=False
        )

        total_units = performance["units_sold"].sum()
        total_product_revenue = performance["revenue"].sum()

        a, b = st.columns(2)

        a.metric("Total Units Sold", f"{total_units:,.0f}")
        b.metric(
            "Product Sales Revenue",
            f"₹{total_product_revenue:,.2f}"
        )

        st.divider()

        st.markdown("### Top Selling Products")

        top_products = (
            performance.head(10)
            .sort_values("units_sold")
        )

        fig = px.bar(
            top_products,
            x="units_sold",
            y="name",
            orientation="h",
            color="units_sold",
            title="Top 10 Products by Units Sold",
            color_continuous_scale=[
                "#123b2c", "#19b765", "#5cff9b"
            ]
        )

        fig = apply_dark_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.markdown("### Product Revenue Analysis")

        revenue_data = (
            performance.sort_values(
                "revenue",
                ascending=False
            ).head(10)
        )

        fig = px.bar(
            revenue_data,
            x="name",
            y="revenue",
            title="Top 10 Products by Revenue",
            color="revenue",
            color_continuous_scale=[
                "#123b2c", "#19b765", "#5cff9b"
            ]
        )

        fig = apply_dark_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.markdown("### Complete Product Performance")

        st.dataframe(
            performance,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No product sales data available.")


# ---------------- FOOTER ----------------
st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px; color:#719780;">
        🌿 <b style="color:#5cff9b;">GREENLEAF GROcers</b>
        <br>
        Inventory Management | Sales Analytics | Business Intelligence
    </div>
    """,
    unsafe_allow_html=True
)
