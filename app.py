from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ------------------------------------------------------------
# Supply Chain Performance Analysis
# Bilingual portfolio dashboard using synthetic demonstration data.
# ------------------------------------------------------------

st.set_page_config(
    page_title="供应链运营分析 | Supply Chain Analytics",
    page_icon="📦",
    layout="wide",
)

DATA_DIR = Path(__file__).parent / "data"


@st.cache_data
def load_data():
    """Load synthetic order and inventory data and parse date columns."""
    orders = pd.read_csv(DATA_DIR / "orders.csv")
    inventory = pd.read_csv(DATA_DIR / "inventory.csv")

    for column in ["order_date", "promised_date", "delivery_date"]:
        orders[column] = pd.to_datetime(orders[column], errors="coerce")

    return orders, inventory


orders, inventory = load_data()

# -----------------------------
# Bilingual labels
# -----------------------------
ZH = {
    "sidebar_title": "📦 供应链数据分析",
    "sidebar_caption": "求职作品集项目｜模拟数据",
    "language": "界面语言 / Language",
    "date_range": "订单日期范围",
    "region": "地区",
    "supplier": "供应商",
    "shipping_mode": "运输方式",
    "no_data": "当前筛选条件下没有匹配的订单，请调整筛选条件。",
    "title": "📦 供应链运营绩效分析",
    "subtitle": "分析订单履约、供应商表现、运输效率与库存风险。所有记录均为模拟演示数据，并非真实企业数据。",
    "total_orders": "总订单量（Total Orders）",
    "otd": "准时交付率（OTD）",
    "fill_rate": "订单满足率（Fill Rate）",
    "avg_fulfillment": "平均履约时间（Avg. Fulfilment）",
    "freight_cost": "运输费用（Freight Cost）",
    "filtered_data": "筛选数据",
    "delivered_orders": "已交付订单",
    "open_orders": "未完成订单",
    "avg_freight": "平均每单运输费",
    "executive_summary": "管理层摘要（Executive Summary）",
    "delivery_performance": "交付表现",
    "supplier_watchlist": "供应商关注名单",
    "inventory_watchlist": "库存关注名单",
    "late_of": "笔已交付订单延迟，当前准时交付率为",
    "lowest_supplier": "在当前筛选数据中，准时交付率最低的供应商是",
    "review_causes": "建议进一步检查其延迟订单和根本原因。",
    "no_supplier": "当前筛选条件下没有可用于计算的已交付供应商订单。",
    "below_reorder": "个 SKU 低于补货点；",
    "low_days": "个 SKU 的库存可用天数少于 15 天。",
    "recommendations": "基于当前数据的建议措施",
    "rec_1": "交付：按供应商、运输方式和地区拆分延迟订单，先验证延迟来源，再确定责任环节。",
    "rec_2": "供应商：联系低准时交付率供应商，要求说明原因并制定纠正措施；持续追踪后续订单表现。",
    "rec_3": "库存：优先检查低于补货点的 SKU；即使尚未触及补货点，也应关注库存可用天数较低的商品。",
    "rec_4": "运输：结合客户时效要求比较运输费用与履约时间，不应只因速度更快就全面切换运输方式。",
    "tab_orders": "订单概览",
    "tab_supplier": "供应商表现",
    "tab_inventory": "库存分析",
    "tab_transport": "运输分析",
    "tab_definitions": "指标口径与数据说明",
    "monthly_orders": "月度订单量",
    "month": "月份",
    "orders": "订单量",
    "fill_by_category": "各商品类别订单满足率",
    "category": "商品类别",
    "status": "订单状态",
    "delivered_vs_open": "已交付与未完成订单",
    "delivered": "已交付",
    "open": "未完成",
    "no_delivered": "当前筛选条件下没有已交付订单。",
    "supplier_otd": "供应商准时交付率",
    "delivered_count": "已交付订单数",
    "on_time_count": "按时交付订单数",
    "otd_rate": "准时交付率",
    "supplier_note": "供应商准时交付率 = 按承诺日期或之前交付的订单数 ÷ 该供应商已交付订单数。此处供应商字段是订单数据中的关联字段，并非独立采购到货记录。",
    "inventory_note": "库存数据是单独的时点快照，用于补货点和库存可用天数分析；它没有与历史订单逐笔关联，因此不能据此计算历史库存周转率。",
    "inventory_vs_reorder": "现有库存量与补货点对比",
    "product": "商品",
    "units": "数量（件）",
    "on_hand": "现有库存量",
    "reorder_point": "补货点",
    "inventory_table": "库存明细",
    "sku": "SKU 编码",
    "avg_daily_demand": "日均需求量",
    "days_inventory": "库存可用天数",
    "below_reorder_question": "低于补货点？",
    "low_coverage": "库存可用天数低于 15 天的关注商品：",
    "not_below": "当前库存快照中，没有 SKU 低于 15 天库存可用天数。",
    "not_below_reorder": "当前库存快照中，没有 SKU 低于补货点。",
    "transport_cost_time": "运输费用与平均履约时间",
    "avg_freight_order": "平均每单运输费用（美元）",
    "avg_days": "平均履约时间（天）",
    "total_freight": "运输费用合计（美元）",
    "mode": "运输方式",
    "transport_note": "平均每单运输费用 = 运输费用合计 ÷ 订单数。该指标不是每英里或每件商品的运输成本；当前数据不含运输距离、重量和承运商信息。",
    "definitions": "核心指标定义",
    "data_limits": "数据限制与使用说明",
    "def_otd": "准时交付率（OTD）：已交付订单中，实际交付日期不晚于承诺日期的订单数 ÷ 已交付订单数。未完成订单不纳入 OTD 分母。",
    "def_fill": "订单满足率（Fill Rate）：实际交付数量合计 ÷ 订购数量合计。当前模拟数据将未完成订单的已交付数量记为 0。",
    "def_fulfillment": "平均履约时间：仅对已交付订单计算，实际交付日期减去下单日期的平均日历天数。",
    "def_freight": "运输费用：订单数据中 freight_cost 字段的合计。",
    "def_avg_freight": "平均每单运输费用：运输费用合计 ÷ 订单数量。",
    "def_days": "库存可用天数：现有库存量 ÷ 日均需求量，是基于库存快照的估算值。",
    "def_reorder": "补货点（Reorder Point）：库存触及该阈值时应评估是否启动补货；实际补货还需考虑提前期、安全库存和需求波动。",
    "limit_1": "订单和库存记录均为专门生成的模拟演示数据，不代表真实企业运营表现。",
    "limit_2": "库存文件是独立库存快照，没有与历史订单逐笔关联。",
    "limit_3": "因此，本项目当前版本不计算历史库存周转率、真实缺货频率或真实供应商采购到货准时率。",
    "limit_4": "数据不含运输距离、货物重量和承运商层级信息，因此无法计算单位里程成本或路线效率。",
    "limit_5": "分析结论用于展示数据分析方法，不应被描述为真实企业已实现的改善成果。",
    "download_title": "下载筛选后的订单数据",
    "download_button": "下载筛选后的订单 CSV",
    "footer": "Python、Pandas、Streamlit 与 Plotly 构建｜供应链分析求职作品集｜模拟数据",
    "region_values": {"Central": "中部", "East": "东部", "North": "北部", "South": "南部", "West": "西部"},
    "category_values": {"Electronics": "电子产品", "Furniture": "家具", "Home": "家居用品", "Stationery": "文具"},
    "mode_values": {"Economy": "经济型运输", "Express": "加急运输", "Standard": "标准运输"},
    "status_values": {"Delivered": "已交付", "Open": "未完成"},
    "supplier_name": "供应商名称",
    "product_values": {"Wireless Mouse": "无线鼠标（Wireless Mouse）", "Keyboard": "键盘（Keyboard）", "USB-C Hub": "USB-C 扩展坞（USB-C Hub）", "Office Chair": "办公椅（Office Chair）", "Desk Lamp": "台灯（Desk Lamp）", "Notebook Pack": "笔记本套装（Notebook Pack）", "Water Bottle": "水杯（Water Bottle）", "Monitor Stand": "显示器支架（Monitor Stand）"},
}

EN = {
    "sidebar_title": "📦 Supply Chain Analytics",
    "sidebar_caption": "Portfolio project | Synthetic data",
    "language": "Interface language / 界面语言",
    "date_range": "Order date range",
    "region": "Region",
    "supplier": "Supplier",
    "shipping_mode": "Shipping mode",
    "no_data": "No orders match the selected filters. Please change your filters.",
    "title": "📦 Supply Chain Performance Analysis",
    "subtitle": "Analysis of order fulfilment, supplier performance, transportation and inventory. All records are synthetic demonstration data, not real company data.",
    "total_orders": "Total Orders",
    "otd": "On-Time Delivery (OTD)",
    "fill_rate": "Fill Rate",
    "avg_fulfillment": "Avg. Fulfilment",
    "freight_cost": "Freight Cost",
    "filtered_data": "Filtered data",
    "delivered_orders": "Delivered orders",
    "open_orders": "Open orders",
    "avg_freight": "Average freight cost per order",
    "executive_summary": "Executive Summary",
    "delivery_performance": "Delivery performance",
    "supplier_watchlist": "Supplier watchlist",
    "inventory_watchlist": "Inventory watchlist",
    "late_of": "of",
    "lowest_supplier": "has the lowest supplier OTD",
    "review_causes": "Review its late orders and root causes.",
    "no_supplier": "No delivered supplier orders are available under the current filters.",
    "below_reorder": "SKU(s) are below their reorder point;",
    "low_days": "SKU(s) have less than 15 days of inventory coverage.",
    "recommendations": "Recommended actions based on the current data",
    "rec_1": "Delivery: break down late orders by supplier, shipping mode and region; validate the source before assigning a root cause.",
    "rec_2": "Suppliers: contact low-OTD suppliers, request explanations and corrective action plans, and monitor future performance.",
    "rec_3": "Inventory: review SKUs below reorder point first; also monitor low-days-of-inventory items even if they remain above the threshold.",
    "rec_4": "Transportation: compare freight cost and fulfilment time against customer urgency rather than switching all orders to the fastest mode.",
    "tab_orders": "Order Overview",
    "tab_supplier": "Supplier Performance",
    "tab_inventory": "Inventory",
    "tab_transport": "Transportation",
    "tab_definitions": "Definitions & Data Notes",
    "monthly_orders": "Monthly Order Volume",
    "month": "Month",
    "orders": "Orders",
    "fill_by_category": "Fill Rate by Product Category",
    "category": "Product Category",
    "status": "Order Status",
    "delivered_vs_open": "Delivered vs Open Orders",
    "delivered": "Delivered",
    "open": "Open",
    "no_delivered": "No delivered orders in the current selection.",
    "supplier_otd": "Supplier On-Time Delivery Rate",
    "delivered_count": "Delivered Orders",
    "on_time_count": "On-Time Orders",
    "otd_rate": "OTD Rate",
    "supplier_note": "Supplier OTD = delivered orders delivered on or before the promised date / all delivered orders for that supplier. The supplier field is an attribute in the order dataset, not a separate purchase-receipt record.",
    "inventory_note": "The inventory file is a separate snapshot used for reorder-point and days-of-inventory analysis. It is not linked row-by-row to historical orders, so historical inventory turnover cannot be calculated.",
    "inventory_vs_reorder": "On-Hand Inventory vs Reorder Point",
    "product": "Product",
    "units": "Units",
    "on_hand": "On-hand Quantity",
    "reorder_point": "Reorder Point",
    "inventory_table": "Inventory Details",
    "sku": "SKU",
    "avg_daily_demand": "Avg. Daily Demand",
    "days_inventory": "Days of Inventory",
    "below_reorder_question": "Below Reorder Point?",
    "low_coverage": "Low inventory coverage (<15 days):",
    "not_below": "No SKU is below 15 days of inventory coverage in this snapshot.",
    "not_below_reorder": "No SKU is below its reorder point in this snapshot.",
    "transport_cost_time": "Transportation Cost vs Average Fulfilment Time",
    "avg_freight_order": "Average Freight Cost per Order ($)",
    "avg_days": "Average Fulfilment Time (days)",
    "total_freight": "Total Freight Cost ($)",
    "mode": "Shipping Mode",
    "transport_note": "Average freight cost per order = total freight cost / order count. This is not a cost-per-mile or cost-per-unit measure; distance, weight and carrier-level fields are not available.",
    "definitions": "Metric Definitions",
    "data_limits": "Data Limitations & Notes",
    "def_otd": "On-Time Delivery (OTD): delivered orders with delivery date on/before promised date / all delivered orders. Open orders are excluded from the OTD denominator.",
    "def_fill": "Fill Rate: total delivered quantity / total ordered quantity. Open orders have delivered quantity = 0 in this synthetic dataset.",
    "def_fulfillment": "Average Fulfilment Time: average calendar days from order date to delivery date, for delivered orders only.",
    "def_freight": "Freight Cost: sum of the order-level freight_cost field.",
    "def_avg_freight": "Average Freight Cost per Order: total freight cost / order count.",
    "def_days": "Days of Inventory: on-hand quantity / average daily demand, estimated from the inventory snapshot.",
    "def_reorder": "Reorder Point: a threshold at which replenishment should be evaluated; actual decisions should also consider lead time, safety stock and demand variability.",
    "limit_1": "Order and inventory records are synthetic demonstration data created for this portfolio project; they do not represent real company performance.",
    "limit_2": "The inventory file is a separate snapshot and is not linked row-by-row to historical orders.",
    "limit_3": "Therefore, this version does not calculate historical inventory turnover, actual stockout frequency or actual supplier purchase-order delivery performance.",
    "limit_4": "Distance, shipment weight and carrier-level data are unavailable, so cost-per-mile and route efficiency cannot be assessed.",
    "limit_5": "Findings demonstrate an analytical method and must not be described as improvements achieved by a real company.",
    "download_title": "Download Filtered Order Data",
    "download_button": "Download Filtered Orders as CSV",
    "footer": "Built with Python, Pandas, Streamlit and Plotly | Supply Chain Analytics Portfolio | Synthetic data",
    "region_values": {"Central": "Central", "East": "East", "North": "North", "South": "South", "West": "West"},
    "category_values": {"Electronics": "Electronics", "Furniture": "Furniture", "Home": "Home", "Stationery": "Stationery"},
    "mode_values": {"Economy": "Economy", "Express": "Express", "Standard": "Standard"},
    "status_values": {"Delivered": "Delivered", "Open": "Open"},
    "supplier_name": "Supplier",
    "product_values": {"Wireless Mouse": "Wireless Mouse", "Keyboard": "Keyboard", "USB-C Hub": "USB-C Hub", "Office Chair": "Office Chair", "Desk Lamp": "Desk Lamp", "Notebook Pack": "Notebook Pack", "Water Bottle": "Water Bottle", "Monitor Stand": "Monitor Stand"},
}

# -----------------------------
# Language selector and filters
# -----------------------------
st.sidebar.title("📦 Supply Chain Analytics | 供应链分析")
language_choice = st.sidebar.radio(
    "界面语言 / Language",
    options=["中文", "English"],
    horizontal=True,
    index=0,
)
t = ZH if language_choice == "中文" else EN

st.sidebar.caption(t["sidebar_caption"])
min_date = orders["order_date"].min().date()
max_date = orders["order_date"].max().date()
date_range = st.sidebar.date_input(
    t["date_range"],
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

all_regions = sorted(orders["region"].dropna().unique().tolist())
all_suppliers = sorted(orders["supplier"].dropna().unique().tolist())
all_modes = sorted(orders["shipping_mode"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect(
    t["region"], all_regions, default=all_regions,
    format_func=lambda value: t["region_values"].get(value, value),
)
selected_suppliers = st.sidebar.multiselect(
    t["supplier"], all_suppliers, default=all_suppliers
)
selected_modes = st.sidebar.multiselect(
    t["shipping_mode"], all_modes, default=all_modes,
    format_func=lambda value: t["mode_values"].get(value, value),
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = orders[
    orders["order_date"].dt.date.between(start_date, end_date)
    & orders["region"].isin(selected_regions)
    & orders["supplier"].isin(selected_suppliers)
    & orders["shipping_mode"].isin(selected_modes)
].copy()

st.title(t["title"])
st.caption(t["subtitle"])

if filtered.empty:
    st.warning(t["no_data"])
    st.stop()

# -----------------------------
# KPI calculations
# -----------------------------
delivered = filtered[filtered["delivery_status"].eq("Delivered")].copy()
if not delivered.empty:
    delivered["on_time"] = delivered["delivery_date"].le(delivered["promised_date"])
    delivered["fulfillment_days"] = (
        delivered["delivery_date"] - delivered["order_date"]
    ).dt.days
    otd_rate = float(delivered["on_time"].mean())
    avg_fulfillment_days = float(delivered["fulfillment_days"].mean())
else:
    delivered["on_time"] = pd.Series(dtype=bool)
    delivered["fulfillment_days"] = pd.Series(dtype=float)
    otd_rate = 0.0
    avg_fulfillment_days = 0.0

order_count = int(filtered["order_id"].nunique())
ordered_units = int(filtered["ordered_qty"].sum())
delivered_units = int(filtered["delivered_qty"].sum())
fill_rate = delivered_units / ordered_units if ordered_units else 0.0
freight_total = float(filtered["freight_cost"].sum())
avg_freight_per_order = freight_total / order_count if order_count else 0.0
open_orders = int(filtered["delivery_status"].eq("Open").sum())
late_orders = int((~delivered["on_time"]).sum()) if not delivered.empty else 0

# Inventory is a separate current snapshot, not joined to historical orders.
inv = inventory.copy()
inv["days_of_inventory"] = inv["on_hand_qty"] / inv["avg_daily_demand"].replace(0, pd.NA)
inv["below_reorder_point"] = inv["on_hand_qty"] < inv["reorder_point"]
inv["low_coverage"] = inv["days_of_inventory"] < 15
below_reorder_count = int(inv["below_reorder_point"].sum())
low_coverage_count = int(inv["low_coverage"].sum())

# -----------------------------
# KPI cards and summary
# -----------------------------
kpi_columns = st.columns(5)
kpi_columns[0].metric(t["total_orders"], f"{order_count:,}")
kpi_columns[1].metric(t["otd"], f"{otd_rate:.1%}")
kpi_columns[2].metric(t["fill_rate"], f"{fill_rate:.1%}")
kpi_columns[3].metric(t["avg_fulfillment"], f"{avg_fulfillment_days:.1f} 天" if language_choice == "中文" else f"{avg_fulfillment_days:.1f} days")
kpi_columns[4].metric(t["freight_cost"], f"${freight_total:,.0f}")

if language_choice == "中文":
    st.caption(
        f"{t['filtered_data']}：{start_date} 至 {end_date}｜"
        f"{t['delivered_orders']}：{len(delivered):,}｜{t['open_orders']}：{open_orders:,}｜"
        f"{t['avg_freight']}：${avg_freight_per_order:,.2f}"
    )
else:
    st.caption(
        f"{t['filtered_data']}: {start_date} to {end_date} | "
        f"{t['delivered_orders']}: {len(delivered):,} | {t['open_orders']}: {open_orders:,} | "
        f"{t['avg_freight']}: ${avg_freight_per_order:,.2f}"
    )

if not delivered.empty:
    supplier_summary = (
        delivered.groupby("supplier", as_index=False)
        .agg(
            delivered_orders=("order_id", "nunique"),
            on_time_orders=("on_time", "sum"),
            otd_rate=("on_time", "mean"),
        )
        .sort_values("otd_rate")
    )
    worst_supplier = supplier_summary.iloc[0]
    best_supplier = supplier_summary.iloc[-1]
else:
    supplier_summary = pd.DataFrame(
        columns=["supplier", "delivered_orders", "on_time_orders", "otd_rate"]
    )
    worst_supplier = None
    best_supplier = None

st.subheader(t["executive_summary"])
summary_columns = st.columns(3)
with summary_columns[0]:
    st.markdown(f"**{t['delivery_performance']}**")
    if language_choice == "中文":
        st.write(f"{len(delivered):,} 笔已交付订单中，有 {late_orders:,} 笔延迟；当前准时交付率为 {otd_rate:.1%}。")
    else:
        st.write(f"{late_orders:,} of {len(delivered):,} delivered orders were late. The current on-time delivery rate is {otd_rate:.1%}.")
with summary_columns[1]:
    st.markdown(f"**{t['supplier_watchlist']}**")
    if worst_supplier is not None:
        if language_choice == "中文":
            st.write(f"{worst_supplier['supplier']} 的准时交付率最低，为 {worst_supplier['otd_rate']:.1%}。建议进一步检查其延迟订单和原因。")
        else:
            st.write(f"{worst_supplier['supplier']} has the lowest supplier OTD ({worst_supplier['otd_rate']:.1%}) in the selected data. Review its late orders and root causes.")
    else:
        st.write(t["no_supplier"])
with summary_columns[2]:
    st.markdown(f"**{t['inventory_watchlist']}**")
    if language_choice == "中文":
        st.write(f"{below_reorder_count} 个 SKU 低于补货点；{low_coverage_count} 个 SKU 的库存可用天数少于 15 天。")
    else:
        st.write(f"{below_reorder_count} {t['below_reorder']} {low_coverage_count} {t['low_days']}")

with st.expander(t["recommendations"]):
    st.markdown(
        f"1. {t['rec_1']}\n"
        f"2. {t['rec_2']}\n"
        f"3. {t['rec_3']}\n"
        f"4. {t['rec_4']}"
    )

# -----------------------------
# Analysis tabs
# -----------------------------
tab_overview, tab_supplier, tab_inventory, tab_transport, tab_data = st.tabs(
    [t["tab_orders"], t["tab_supplier"], t["tab_inventory"], t["tab_transport"], t["tab_definitions"]]
)

with tab_overview:
    left, right = st.columns(2)
    monthly = (
        filtered.assign(month=filtered["order_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(order_count=("order_id", "nunique"), freight_cost=("freight_cost", "sum"))
    )
    left.plotly_chart(
        px.line(
            monthly, x="month", y="order_count", markers=True,
            title=t["monthly_orders"],
            labels={"month": t["month"], "order_count": t["orders"]},
        ), use_container_width=True,
    )

    category = (
        filtered.groupby("category", as_index=False)
        .agg(ordered_qty=("ordered_qty", "sum"), delivered_qty=("delivered_qty", "sum"))
    )
    category["fill_rate"] = category["delivered_qty"] / category["ordered_qty"].replace(0, pd.NA)
    category["category_display"] = category["category"].map(t["category_values"])
    right.plotly_chart(
        px.bar(
            category, x="category_display", y="fill_rate", text="fill_rate",
            title=t["fill_by_category"],
            labels={"category_display": t["category"], "fill_rate": t["fill_rate"]},
        ).update_traces(texttemplate="%{text:.1%}", textposition="outside"),
        use_container_width=True,
    )

    status_map = t["status_values"]
    status = filtered["delivery_status"].value_counts().rename_axis("status").reset_index(name="orders")
    status["status_display"] = status["status"].map(status_map)
    st.markdown(f"**{t['status']}**")
    st.plotly_chart(
        px.pie(
            status, names="status_display", values="orders", hole=0.55,
            title=t["delivered_vs_open"],
        ), use_container_width=True,
    )

with tab_supplier:
    if supplier_summary.empty:
        st.info(t["no_delivered"])
    else:
        supplier_chart = supplier_summary.sort_values("otd_rate", ascending=True)
        fig = px.bar(
            supplier_chart, x="supplier", y="otd_rate", text="otd_rate",
            title=t["supplier_otd"],
            labels={"supplier": t["supplier_name"], "otd_rate": t["otd_rate"]},
            range_y=[0, 1],
        )
        fig.update_traces(texttemplate="%{text:.1%}", textposition="outside")
        st.plotly_chart(fig, use_container_width=True)

        supplier_display = supplier_summary[["supplier", "delivered_orders", "on_time_orders", "otd_rate"]].copy()
        supplier_display["otd_rate"] = supplier_display["otd_rate"].map(lambda value: f"{value:.1%}")
        supplier_display = supplier_display.rename(columns={
            "supplier": t["supplier_name"],
            "delivered_orders": t["delivered_count"],
            "on_time_orders": t["on_time_count"],
            "otd_rate": t["otd_rate"],
        })
        st.dataframe(supplier_display, use_container_width=True, hide_index=True)
        st.caption(t["supplier_note"])

with tab_inventory:
    st.info(t["inventory_note"])
    inv_chart = inv.sort_values("on_hand_qty").copy()
    inv_chart["product_display"] = inv_chart["product_name"].map(t["product_values"])
    fig = go.Figure()
    fig.add_trace(go.Bar(x=inv_chart["product_display"], y=inv_chart["on_hand_qty"], name=t["on_hand"]))
    fig.add_trace(go.Scatter(x=inv_chart["product_display"], y=inv_chart["reorder_point"], name=t["reorder_point"], mode="markers+lines"))
    fig.update_layout(title=t["inventory_vs_reorder"], xaxis_title=t["product"], yaxis_title=t["units"], legend_title=t["inventory_table"])
    st.plotly_chart(fig, use_container_width=True)

    inv_display = inv[["sku", "product_name", "on_hand_qty", "reorder_point", "avg_daily_demand", "days_of_inventory", "below_reorder_point"]].copy()
    inv_display["product_name"] = inv_display["product_name"].map(t["product_values"])
    inv_display = inv_display.rename(columns={
        "sku": t["sku"], "product_name": t["product"], "on_hand_qty": t["on_hand"],
        "reorder_point": t["reorder_point"], "avg_daily_demand": t["avg_daily_demand"],
        "days_of_inventory": t["days_inventory"], "below_reorder_point": t["below_reorder_question"],
    })
    st.dataframe(
        inv_display.style.format({t["days_inventory"]: "{:.1f}"}),
        use_container_width=True, hide_index=True,
    )

    watch = inv[inv["low_coverage"]].sort_values("days_of_inventory")
    if not watch.empty:
        watch_names = "、".join(watch["product_name"].tolist()) if language_choice == "中文" else ", ".join(watch["product_name"].tolist())
        st.warning(f"{t['low_coverage']} {watch_names}." if language_choice == "English" else f"{t['low_coverage']}{watch_names}。")
    else:
        st.success(t["not_below"])
    if below_reorder_count == 0:
        st.caption(t["not_below_reorder"])

with tab_transport:
    transport = (
        filtered.groupby("shipping_mode", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            freight_total=("freight_cost", "sum"),
            avg_freight_per_order=("freight_cost", "mean"),
        )
    )
    if not delivered.empty:
        transport_delivery = delivered.groupby("shipping_mode", as_index=False).agg(
            avg_fulfillment_days=("fulfillment_days", "mean"),
            otd_rate=("on_time", "mean"),
        )
        transport = transport.merge(transport_delivery, on="shipping_mode", how="left")
    else:
        transport["avg_fulfillment_days"] = 0.0
        transport["otd_rate"] = 0.0

    transport["shipping_mode_display"] = transport["shipping_mode"].map(t["mode_values"])
    fig = px.scatter(
        transport, x="avg_freight_per_order", y="avg_fulfillment_days",
        size="orders", color="shipping_mode_display", text="shipping_mode_display",
        title=t["transport_cost_time"],
        labels={
            "avg_freight_per_order": t["avg_freight_order"],
            "avg_fulfillment_days": t["avg_days"],
            "orders": t["orders"],
            "shipping_mode_display": t["mode"],
        },
    )
    fig.update_traces(textposition="top center")
    st.plotly_chart(fig, use_container_width=True)

    transport_display = transport[["shipping_mode_display", "orders", "freight_total", "avg_freight_per_order", "avg_fulfillment_days", "otd_rate"]].copy()
    transport_display = transport_display.rename(columns={
        "shipping_mode_display": t["mode"], "orders": t["orders"],
        "freight_total": t["total_freight"], "avg_freight_per_order": t["avg_freight_order"],
        "avg_fulfillment_days": t["avg_days"], "otd_rate": t["otd_rate"],
    })
    st.dataframe(
        transport_display.style.format({
            t["total_freight"]: "${:,.2f}",
            t["avg_freight_order"]: "${:,.2f}",
            t["avg_days"]: "{:.1f}",
            t["otd_rate"]: "{:.1%}",
        }), use_container_width=True, hide_index=True,
    )
    st.caption(t["transport_note"])

with tab_data:
    st.subheader(t["definitions"])
    st.markdown(
        f"- {t['def_otd']}\n"
        f"- {t['def_fill']}\n"
        f"- {t['def_fulfillment']}\n"
        f"- {t['def_freight']}\n"
        f"- {t['def_avg_freight']}\n"
        f"- {t['def_days']}\n"
        f"- {t['def_reorder']}"
    )
    st.subheader(t["data_limits"])
    st.markdown(
        f"- {t['limit_1']}\n"
        f"- {t['limit_2']}\n"
        f"- {t['limit_3']}\n"
        f"- {t['limit_4']}\n"
        f"- {t['limit_5']}"
    )

    st.subheader(t["download_title"])
    csv_bytes = filtered.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label=t["download_button"],
        data=csv_bytes,
        file_name="filtered_supply_chain_orders.csv",
        mime="text/csv",
    )

st.divider()
st.caption(t["footer"])
