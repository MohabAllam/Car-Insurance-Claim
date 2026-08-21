import streamlit as st
import pandas as pd
import plotly.express as px
from ui_theme import inject_custom_css, apply_plotly_theme, render_metric_card, render_insight_card, PALETTE

# 1. Page Configuration
st.set_page_config(
    page_title="Car Insurance Analytics | Executive Home",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject Custom Theme Styling
inject_custom_css()

# 3. Load Data Function with Caching
@st.cache_data
def load_data():
    df = pd.read_csv('cleaned_data.csv')
    df['Claim_Label'] = df['claim_flag'].map({0: 'No Claim', 1: 'Filed Claim'})
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading dataset `cleaned_data.csv`: {e}")
    st.stop()

# 4. Hero Section Banner
st.markdown("""
<div class="hero-container">
    <div class="hero-title">🚗 Car Insurance Portfolio & Claim Risk Dashboard</div>
    <div class="hero-subtitle">
        An interactive data analytics & machine learning dashboard. Explore historical insurance policyholder data, 
        understand key drivers of insurance claims, and utilize machine learning for instant risk prediction.
    </div>
</div>
""", unsafe_allow_html=True)

# 5. Key Executive Metrics Row
st.markdown("<h3 style='color:#0F172A;'>📊 Executive Portfolio Overview</h3>", unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)

total_records = len(df)
claim_count = (df['claim_flag'] == 1).sum()
claim_rate = (claim_count / total_records) * 100
avg_bluebook = df['bluebook'].mean()
avg_income = df['income'].mean()

with col1:
    render_metric_card("Total Policyholders", f"{total_records:,}", "Active & Historical Records", "#0284C7")

with col2:
    render_metric_card("Claim Rate", f"{claim_rate:.1f}%", f"{claim_count:,} Total Claims", "#E11D48")

with col3:
    render_metric_card("Avg Vehicle Value", f"${avg_bluebook:,.0f}", "Bluebook Estimate", "#059669")

with col4:
    render_metric_card("Avg Driver Income", f"${avg_income:,.0f}", "Annual Income", "#D97706")

st.markdown("---")

# 6. Non-Technical Interactive Visualizations Section
st.markdown("<h3 style='color:#0F172A;'>📈 Visual Portfolio Breakdown</h3>", unsafe_allow_html=True)

tab1, tab2 = st.tabs(["Overview Charts", "Demographic Summary"])

with tab1:
    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        st.markdown("<h4 style='color:#0F172A;'>Portfolio Claim Distribution</h4>", unsafe_allow_html=True)
        claim_counts = df['Claim_Label'].value_counts().reset_index()
        claim_counts.columns = ['Status', 'Count']
        
        fig_pie = px.pie(
            claim_counts,
            names='Status',
            values='Count',
            hole=0.42,
            color='Status',
            color_discrete_map={'No Claim': '#0284C7', 'Filed Claim': '#E11D48'}
        )
        fig_pie.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate="<b>%{label}</b><br>Policyholders: %{value:,}<br>Share: %{percent}"
        )
        apply_plotly_theme(fig_pie)
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_chart2:
        st.markdown("<h4 style='color:#0F172A;'>Policyholders by Vehicle Type</h4>", unsafe_allow_html=True)
        car_counts = df['car_type'].value_counts().reset_index()
        car_counts.columns = ['Car Type', 'Count']
        
        fig_car = px.bar(
            car_counts,
            x='Car Type',
            y='Count',
            color='Car Type',
            color_discrete_sequence=PALETTE['colors_list'],
            text='Count'
        )
        fig_car.update_traces(
            texttemplate='%{text:,}',
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Count: %{y:,}"
        )
        apply_plotly_theme(fig_car)
        st.plotly_chart(fig_car, use_container_width=True)

    render_insight_card(
        "Claim Frequency Highlights",
        f"Out of <b>{total_records:,}</b> insured policies, <b>{claim_rate:.1f}%</b> filed a claim. "
        "Vehicles are predominantly SUV, Minivan, and Sedan, providing a balanced dataset for risk analytics."
    )

with tab2:
    col_chart3, col_chart4 = st.columns(2)

    with col_chart3:
        st.markdown("<h4 style='color:#0F172A;'>Policyholders by Urbanicity</h4>", unsafe_allow_html=True)
        urban_counts = df['urbanicity'].value_counts().reset_index()
        urban_counts.columns = ['Urbanicity', 'Count']
        
        fig_urban = px.pie(
            urban_counts,
            names='Urbanicity',
            values='Count',
            hole=0.4,
            color_discrete_sequence=['#4F46E5', '#059669']
        )
        fig_urban.update_traces(
            textinfo='percent+label',
            hovertemplate="<b>%{label}</b><br>Policyholders: %{value:,}"
        )
        apply_plotly_theme(fig_urban)
        st.plotly_chart(fig_urban, use_container_width=True)

    with col_chart4:
        st.markdown("<h4 style='color:#0F172A;'>Policyholders by Occupation</h4>", unsafe_allow_html=True)
        occ_counts = df['occupation'].fillna('Unknown').value_counts().reset_index()
        occ_counts.columns = ['Occupation', 'Count']
        
        fig_occ = px.bar(
            occ_counts,
            y='Occupation',
            x='Count',
            orientation='h',
            color='Occupation',
            color_discrete_sequence=PALETTE['colors_list']
        )
        fig_occ.update_layout(yaxis=dict(autorange="reversed"))
        apply_plotly_theme(fig_occ)
        st.plotly_chart(fig_occ, use_container_width=True)

st.markdown("---")

# 7. Project & Data Dictionary Section
st.markdown("<h3 style='color:#0F172A;'>📚 Project Structure & Data Dictionary</h3>", unsafe_allow_html=True)

with st.expander("📌 View Project Architecture & Methodology", expanded=False):
    st.markdown("""
    <div style="color: #334155; line-height: 1.7;">
    This project is structured into three core phases:
    <ol>
        <li><b>Data Preprocessing & Cleaning</b>: Standardized numerical features (income, home value, bluebook value, car age) and missing value imputations.</li>
        <li><b>Exploratory Risk Analysis (Target Analysis Page)</b>: Bivariate analysis comparing policyholder characteristics against target <code>claim_flag</code>.</li>
        <li><b>Predictive Modeling (Claim Prediction Page)</b>: Trained Random Forest Classifier for instant claim risk evaluation.</li>
    </ol>
    </div>
    """, unsafe_allow_html=True)

with st.expander("🔍 Dataset Explorer & Feature Dictionary", expanded=False):
    st.dataframe(df.head(100), use_container_width=True)
    
    st.markdown("<h4 style='color:#0F172A;'>Column Definitions</h4>", unsafe_allow_html=True)
    dict_data = [
        {"Column": "claim_flag", "Type": "Categorical (Target)", "Description": "1 if claim was filed, 0 if no claim"},
        {"Column": "age", "Type": "Numeric", "Description": "Driver age in years"},
        {"Column": "income", "Type": "Numeric ($)", "Description": "Annual driver income"},
        {"Column": "home_val", "Type": "Numeric ($)", "Description": "Home property value"},
        {"Column": "bluebook", "Type": "Numeric ($)", "Description": "Estimated vehicle bluebook value"},
        {"Column": "car_type", "Type": "Categorical", "Description": "Vehicle body type (Sedan, SUV, Minivan, Sports Car, etc.)"},
        {"Column": "car_use", "Type": "Categorical", "Description": "Vehicle usage (Private or Commercial)"},
        {"Column": "urbanicity", "Type": "Categorical", "Description": "Living area type (Highly Urban/Urban vs Highly Rural/Rural)"},
        {"Column": "mvr_pts", "Type": "Numeric", "Description": "Motor Vehicle Record violation points"},
        {"Column": "revoked", "Type": "Categorical", "Description": "License revoked status in the last 7 years (Yes/No)"},
        {"Column": "clm_freq", "Type": "Numeric", "Description": "Number of claims filed in the past 5 years"},
        {"Column": "oldclaim", "Type": "Numeric ($)", "Description": "Total payout amount for claims in the past 5 years"}
    ]
    st.table(pd.DataFrame(dict_data))

# Footer
st.markdown("---")
st.caption("Car Insurance Analytics Pipeline • Streamlit Light Theme & Plotly Express")
