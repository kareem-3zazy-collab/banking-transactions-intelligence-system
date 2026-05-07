"""
Banking Transactions Intelligence System - Streamlit Dashboard
Clean dark dashboard with cached CSV loading and lighter computations.
"""

import os
import pandas as pd
import streamlit as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ─────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Banking Intelligence System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ─────────────────────────────────────────────────────────────
# Dark UI CSS
# ─────────────────────────────────────────────────────────────

st.markdown(
    """
    <style>
        /* Main app background */
        .stApp {
            background-color: #0b0f17;
            color: #f5f7fa;
        }

        /* Main container spacing */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            padding-left: 3rem;
            padding-right: 3rem;
            max-width: 1400px;
        }

        /* Sidebar background */
        [data-testid="stSidebar"] {
            background-color: #111827;
            border-right: 1px solid #1f2937;
        }

        [data-testid="stSidebar"] * {
            color: #f9fafb !important;
        }

        /* Sidebar radio buttons */
        div[role="radiogroup"] label {
            background: transparent !important;
            border-radius: 10px;
            padding: 0.35rem 0.4rem;
        }

        div[role="radiogroup"] label:hover {
            background-color: #1f2937 !important;
        }

        /* Remove default top clutter */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* Titles */
        h1 {
            color: #ffffff !important;
            font-size: 2rem !important;
            font-weight: 800 !important;
            margin-bottom: 0.2rem !important;
        }

        h2, h3 {
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        /* Caption */
        .caption-text {
            color: #9ca3af;
            font-size: 1rem;
            margin-bottom: 2rem;
        }

        /* KPI cards */
        [data-testid="stMetric"] {
            background-color: #111827;
            border: 1px solid #1f2937;
            padding: 1rem;
            border-radius: 16px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        }

        [data-testid="stMetricLabel"] {
            color: #9ca3af !important;
        }

        [data-testid="stMetricValue"] {
            color: #ffffff !important;
            font-size: 1.7rem !important;
        }

        /* Expander */
        .streamlit-expanderHeader {
            background-color: #111827 !important;
            border-radius: 10px !important;
            color: #ffffff !important;
        }

        /* Dataframes */
        [data-testid="stDataFrame"] {
            border-radius: 12px;
            overflow: hidden;
        }

        /* Inputs */
        .stSelectbox div[data-baseweb="select"] > div {
            background-color: #111827;
            border-color: #374151;
            color: #ffffff;
        }

        /* Warnings / info cleaner spacing */
        .stAlert {
            border-radius: 12px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ─────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

PATHS = {
    "transactions": os.path.join(BASE_DIR, "data", "processed", "transactions_cleaned.csv"),
    "fraud": os.path.join(BASE_DIR, "data", "output", "fraud_scored_transactions.csv"),
    "segments": os.path.join(BASE_DIR, "data", "output", "customer_segments.csv"),
    "model_comp": os.path.join(BASE_DIR, "data", "output", "model_comparison.csv"),
    "model_pred": os.path.join(BASE_DIR, "data", "output", "model_predictions_sample.csv"),
}


# ─────────────────────────────────────────────────────────────
# Cached Loaders
# ─────────────────────────────────────────────────────────────

@st.cache_data(show_spinner=False)
def load_csv(path, usecols=None):
    if not os.path.exists(path):
        return None

    try:
        return pd.read_csv(path, usecols=usecols)
    except Exception:
        return None


@st.cache_data(show_spinner=False)
def load_transactions_for_overview(path):
    cols = ["customer_id", "amount", "merchant_category", "month", "is_fraud"]
    return load_csv(path, usecols=cols)


@st.cache_data(show_spinner=False)
def load_fraud_data(path):
    return load_csv(path)


@st.cache_data(show_spinner=False)
def load_segments_data(path):
    return load_csv(path)


@st.cache_data(show_spinner=False)
def load_model_data(comp_path, pred_path):
    return load_csv(comp_path), load_csv(pred_path)


def missing_file_message(notebook_name):
    st.warning(f"Required file is missing. Please run **{notebook_name}** first.")


# ─────────────────────────────────────────────────────────────
# Small Helpers
# ─────────────────────────────────────────────────────────────

def app_header():
    st.markdown("# 🏦 Banking Transactions Intelligence System")
    st.markdown(
        '<div class="caption-text">Fraud Monitoring · Customer Insights · ML Classification Dashboard</div>',
        unsafe_allow_html=True,
    )


def safe_metric(col, label, value):
    col.metric(label, value)


def format_money(value):
    try:
        return f"${value:,.0f}"
    except Exception:
        return "$0"


def format_number(value):
    try:
        return f"{int(value):,}"
    except Exception:
        return "0"


def plot_bar(data, x, y, title, rotation=35):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    fig.patch.set_facecolor("#ffffff")
    ax.bar(data[x].astype(str), data[y])
    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.set_xlabel("")
    ax.set_ylabel(y)
    ax.tick_params(axis="x", rotation=rotation, labelsize=8)
    ax.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def plot_line(data, x, y, title):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    fig.patch.set_facecolor("#ffffff")
    ax.plot(data[x], data[y], marker="o", linewidth=2)
    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.grid(alpha=0.25)
    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────

st.sidebar.markdown("## 🏦 Navigation")

page = st.sidebar.radio(
    "Choose page",
    ["Overview", "Fraud Monitoring", "Customer Intelligence", "Model Performance"],
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.caption("Big Data Project")
st.sidebar.caption("PySpark · Spark SQL · Streamlit")


# ─────────────────────────────────────────────────────────────
# Page 1: Overview
# ─────────────────────────────────────────────────────────────

def page_overview():
    app_header()

    df = load_transactions_for_overview(PATHS["transactions"])

    if df is None:
        missing_file_message("02_data_cleaning.ipynb")
        return

    st.markdown("## Key Metrics")

    c1, c2, c3, c4, c5 = st.columns(5)

    safe_metric(c1, "Transactions", format_number(len(df)))
    safe_metric(c2, "Customers", format_number(df["customer_id"].nunique()))
    safe_metric(c3, "Total Amount", format_money(df["amount"].sum()))
    safe_metric(c4, "Avg Amount", f"${df['amount'].mean():,.2f}")

    if "is_fraud" in df.columns:
        safe_metric(c5, "Fraud Rate", f"{df['is_fraud'].mean() * 100:.2f}%")
    else:
        safe_metric(c5, "Fraud Rate", "N/A")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("## Transactions by Category")
        cat = (
            df["merchant_category"]
            .value_counts()
            .head(10)
            .reset_index()
        )
        cat.columns = ["merchant_category", "count"]
        plot_bar(cat, "merchant_category", "count", "Top Merchant Categories")

    with col2:
        st.markdown("## Monthly Trend")
        monthly = df.groupby("month").size().reset_index(name="transactions").sort_values("month")
        plot_line(monthly, "month", "transactions", "Monthly Transaction Count")

    with st.expander("Preview data"):
        st.dataframe(df.head(20), use_container_width=True, hide_index=True)


# ─────────────────────────────────────────────────────────────
# Page 2: Fraud Monitoring
# ─────────────────────────────────────────────────────────────

def page_fraud():
    app_header()
    st.markdown("## 🚨 Fraud Monitoring")

    df = load_fraud_data(PATHS["fraud"])

    if df is None:
        missing_file_message("04_fraud_detection_rules.ipynb")
        return

    if "risk_level" in df.columns:
        df["risk_level"] = df["risk_level"].astype(str).str.lower()

    st.markdown("### Risk Overview")

    c1, c2, c3, c4 = st.columns(4)

    if "risk_level" in df.columns:
        risk_counts = df["risk_level"].value_counts()
        safe_metric(c1, "High Risk", format_number(risk_counts.get("high", 0)))
        safe_metric(c2, "Medium Risk", format_number(risk_counts.get("medium", 0)))
        safe_metric(c3, "Low Risk", format_number(risk_counts.get("low", 0)))
    else:
        safe_metric(c1, "High Risk", "N/A")
        safe_metric(c2, "Medium Risk", "N/A")
        safe_metric(c3, "Low Risk", "N/A")

    if "risk_score" in df.columns:
        safe_metric(c4, "Avg Risk Score", f"{df['risk_score'].mean():.2f}")
    else:
        safe_metric(c4, "Avg Risk Score", "N/A")

    st.markdown("---")

    f1, f2 = st.columns(2)

    with f1:
        if "risk_level" in df.columns:
            risk_options = ["All"] + sorted(df["risk_level"].dropna().unique().tolist())
            selected_risk = st.selectbox("Risk Level", risk_options)
        else:
            selected_risk = "All"

    with f2:
        if "merchant_category" in df.columns:
            cat_options = ["All"] + sorted(df["merchant_category"].dropna().unique().tolist())
            selected_cat = st.selectbox("Merchant Category", cat_options)
        else:
            selected_cat = "All"

    filtered = df.copy()

    if selected_risk != "All" and "risk_level" in filtered.columns:
        filtered = filtered[filtered["risk_level"] == selected_risk]

    if selected_cat != "All" and "merchant_category" in filtered.columns:
        filtered = filtered[filtered["merchant_category"] == selected_cat]

    col1, col2 = st.columns(2)

    with col1:
        if "risk_level" in filtered.columns:
            st.markdown("### Risk Distribution")
            risk_dist = filtered["risk_level"].value_counts().reset_index()
            risk_dist.columns = ["risk_level", "count"]
            plot_bar(risk_dist, "risk_level", "count", "Risk Level Distribution", rotation=0)

    with col2:
        if "risk_level" in df.columns and "merchant_category" in df.columns:
            st.markdown("### High Risk by Category")
            high_risk = df[df["risk_level"] == "high"]
            if len(high_risk) > 0:
                high_cat = (
                    high_risk.groupby("merchant_category")
                    .size()
                    .reset_index(name="count")
                    .sort_values("count", ascending=False)
                    .head(10)
                )
                plot_bar(high_cat, "merchant_category", "count", "High Risk Categories")

    st.markdown("### Filtered Transactions")

    show_cols = [
        "transaction_id",
        "customer_id",
        "transaction_timestamp",
        "amount",
        "merchant_category",
        "is_fraud",
        "risk_score",
        "risk_level",
    ]

    available_cols = [c for c in show_cols if c in filtered.columns]

    st.dataframe(
        filtered[available_cols].head(50),
        use_container_width=True,
        hide_index=True,
    )


# ─────────────────────────────────────────────────────────────
# Page 3: Customer Intelligence
# ─────────────────────────────────────────────────────────────

def page_customers():
    app_header()
    st.markdown("## 👥 Customer Intelligence")

    df = load_segments_data(PATHS["segments"])

    if df is None:
        missing_file_message("05_customer_intelligence.ipynb")
        return

    if "customer_segment" in df.columns:
        df["customer_segment"] = df["customer_segment"].astype(str)

    st.markdown("### Segment Overview")

    total_customers = len(df)
    seg_counts = df["customer_segment"].value_counts() if "customer_segment" in df.columns else pd.Series()

    c1, c2, c3, c4, c5 = st.columns(5)

    safe_metric(c1, "Total Customers", format_number(total_customers))
    safe_metric(c2, "VIP", format_number(seg_counts.get("VIP", seg_counts.get("vip", 0))))
    safe_metric(c3, "Regular", format_number(seg_counts.get("Regular", seg_counts.get("regular", 0))))
    safe_metric(c4, "Dormant", format_number(seg_counts.get("Dormant", seg_counts.get("dormant", 0))))
    safe_metric(c5, "Risky", format_number(seg_counts.get("Risky", seg_counts.get("risky", 0))))

    st.markdown("---")

    if "customer_segment" in df.columns:
        segment_options = ["All"] + sorted(df["customer_segment"].dropna().unique().tolist())
        selected_segment = st.selectbox("Customer Segment", segment_options)

        if selected_segment != "All":
            filtered = df[df["customer_segment"] == selected_segment]
        else:
            filtered = df
    else:
        filtered = df

    col1, col2 = st.columns(2)

    with col1:
        if "customer_segment" in df.columns:
            st.markdown("### Segment Distribution")
            seg_dist = df["customer_segment"].value_counts().reset_index()
            seg_dist.columns = ["customer_segment", "count"]
            plot_bar(seg_dist, "customer_segment", "count", "Customer Segments", rotation=20)

    with col2:
        if "total_amount" in filtered.columns:
            st.markdown("### Top Customers by Amount")
            top_amount = filtered.sort_values("total_amount", ascending=False).head(10)
            plot_bar(top_amount, "customer_id", "total_amount", "Top 10 Customers", rotation=45)

    st.markdown("### Customer Table")

    preferred_cols = [
        "customer_id",
        "transaction_count",
        "total_amount",
        "avg_amount",
        "fraud_rate",
        "high_risk_transaction_count",
        "customer_segment",
    ]

    available_cols = [c for c in preferred_cols if c in filtered.columns]

    st.dataframe(
        filtered[available_cols].head(50),
        use_container_width=True,
        hide_index=True,
    )


# ─────────────────────────────────────────────────────────────
# Page 4: Model Performance
# ─────────────────────────────────────────────────────────────

def page_model():
    app_header()
    st.markdown("## 🤖 Model Performance")

    comp_df, pred_df = load_model_data(PATHS["model_comp"], PATHS["model_pred"])

    if comp_df is None:
        missing_file_message("07_classification_model.ipynb")
        return

    required_metrics = ["auc", "accuracy", "precision", "recall", "f1"]

    for col in required_metrics:
        if col in comp_df.columns:
            comp_df[col] = pd.to_numeric(comp_df[col], errors="coerce")

    if "f1" in comp_df.columns:
        best = comp_df.loc[comp_df["f1"].idxmax()]
    else:
        best = comp_df.iloc[0]

    st.markdown("### Main Metrics")

    c1, c2, c3, c4, c5 = st.columns(5)

    safe_metric(c1, "AUC", f"{best.get('auc', 0):.4f}")
    safe_metric(c2, "Accuracy", f"{best.get('accuracy', 0):.4f}")
    safe_metric(c3, "Precision", f"{best.get('precision', 0):.4f}")
    safe_metric(c4, "Recall", f"{best.get('recall', 0):.4f}")
    safe_metric(c5, "F1-Score", f"{best.get('f1', 0):.4f}")

    st.info(
        "Accuracy can be misleading in fraud detection because most transactions are normal. "
        "Recall and F1-score are more useful for judging how well the model catches fraud."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Model Comparison")
        st.dataframe(comp_df, use_container_width=True, hide_index=True)

    with col2:
        st.markdown("### Metrics Chart")
        available_metrics = [m for m in required_metrics if m in comp_df.columns]

        if len(comp_df) == 1:
            chart_df = pd.DataFrame({
                "metric": available_metrics,
                "value": [comp_df.iloc[0][m] for m in available_metrics],
            })
            plot_bar(chart_df, "metric", "value", "Model Metrics", rotation=25)
        else:
            if "model_name" in comp_df.columns and "f1" in comp_df.columns:
                plot_bar(comp_df, "model_name", "f1", "F1-Score by Model", rotation=25)

    if pred_df is not None:
        st.markdown("### Prediction Sample")

        col1, col2 = st.columns(2)

        with col1:
            if "label" in pred_df.columns:
                label_dist = pred_df["label"].value_counts().reset_index()
                label_dist.columns = ["label", "count"]
                plot_bar(label_dist, "label", "count", "Actual Labels", rotation=0)

        with col2:
            if "prediction" in pred_df.columns:
                pred_dist = pred_df["prediction"].value_counts().reset_index()
                pred_dist.columns = ["prediction", "count"]
                plot_bar(pred_dist, "prediction", "count", "Predicted Labels", rotation=0)

        with st.expander("View prediction sample"):
            st.dataframe(pred_df.head(30), use_container_width=True, hide_index=True)


# ─────────────────────────────────────────────────────────────
# Router
# ─────────────────────────────────────────────────────────────

PAGES = {
    "Overview": page_overview,
    "Fraud Monitoring": page_fraud,
    "Customer Intelligence": page_customers,
    "Model Performance": page_model,
}

PAGES[page]()