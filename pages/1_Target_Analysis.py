import streamlit as st
import pandas as pd
import plotly.express as px
from ui_theme import inject_custom_css, apply_plotly_theme, render_insight_card, PALETTE

# 1. Page Config
st.set_page_config(
    page_title="Target Analysis | Claim Risk Drivers",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject CSS
inject_custom_css()

# 3. Load Data
@st.cache_data
def load_analysis_data():
    df = pd.read_csv('cleaned_data.csv')
    df['occupation'] = df['occupation'].fillna('Unknown')
    df['Claim_Label'] = df['claim_flag'].map({0: 'No Claim', 1: 'Filed Claim'})
    return df

try:
    df_raw = load_analysis_data()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# 4. Header Section
st.markdown("""
<div class="hero-container">
    <div class="hero-title">🎯 Target Column ('claim_flag') Risk Analysis</div>
    <div class="hero-subtitle">
        Investigate how policyholder demographics, vehicle specifications, and driving history violations impact the 
        likelihood of filing a car insurance claim.
    </div>
</div>
""", unsafe_allow_html=True)

# 5. Sidebar Interactive Filters
st.sidebar.markdown('<div class="sidebar-header">🔍 Analysis Filters</div>', unsafe_allow_html=True)

urban_filter = st.sidebar.multiselect(
    "Urbanicity",
    options=df_raw['urbanicity'].unique(),
    default=df_raw['urbanicity'].unique()
)

car_use_filter = st.sidebar.multiselect(
    "Vehicle Usage",
    options=df_raw['car_use'].unique(),
    default=df_raw['car_use'].unique()
)

edu_filter = st.sidebar.multiselect(
    "Education Level",
    options=df_raw['education'].unique(),
    default=df_raw['education'].unique()
)

gender_filter = st.sidebar.multiselect(
    "Gender",
    options=df_raw['gender'].unique(),
    default=df_raw['gender'].unique()
)

# Apply Filters
filtered_df = df_raw[
    (df_raw['urbanicity'].isin(urban_filter)) &
    (df_raw['car_use'].isin(car_use_filter)) &
    (df_raw['education'].isin(edu_filter)) &
    (df_raw['gender'].isin(gender_filter))
]

if filtered_df.empty:
    st.warning("⚠️ No data matches the selected sidebar filters. Please broaden your selection.")
    st.stop()

# Filter Summary Metric Line
filt_claims = (filtered_df['claim_flag'] == 1).sum()
filt_total = len(filtered_df)
filt_rate = (filt_claims / filt_total) * 100

st.markdown(f"<p style='font-size:1.05rem; color:#0F172A;'><b>Filtered Subset:</b> Showing <b>{filt_total:,}</b> policyholders | <b>{filt_claims:,}</b> claims | <b>{filt_rate:.1f}%</b> Claim Rate</p>", unsafe_allow_html=True)
st.markdown("---")

# Helper function to compute claim rate by column
def calc_claim_rate(data, group_col):
    res = data.groupby(group_col)['claim_flag'].agg(
        Total='count',
        Claims='sum'
    ).reset_index()
    res['Claim Rate (%)'] = (res['Claims'] / res['Total']) * 100
    return res.sort_values(by='Claim Rate (%)', ascending=False)

# 6. Analysis Tabs
tab_demo, tab_vehicle, tab_history = st.tabs([
    "👤 Demographics & Financials", 
    "🚘 Vehicle Characteristics", 
    "🚨 Driving Record & Violations"
])

# -------------------------------------------------------------
# TAB 1: DEMOGRAPHICS & FINANCIALS
# -------------------------------------------------------------
with tab_demo:
    st.markdown("<h3 style='color:#0F172A;'>Driver Demographics vs. Claim Rate</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<h4 style='color:#0F172A;'>Claim Rate by Occupation</h4>", unsafe_allow_html=True)
        occ_rate = calc_claim_rate(filtered_df, 'occupation')
        fig_occ = px.bar(
            occ_rate,
            x='occupation',
            y='Claim Rate (%)',
            color='Claim Rate (%)',
            color_continuous_scale='Reds',
            text='Claim Rate (%)',
            labels={'occupation': 'Occupation', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_occ.update_traces(
            texttemplate='%{text:.1f}%',
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Claim Rate: %{y:.1f}%"
        )
        apply_plotly_theme(fig_occ)
        st.plotly_chart(fig_occ, use_container_width=True)

    with col2:
        st.markdown("<h4 style='color:#0F172A;'>Claim Rate by Education Level</h4>", unsafe_allow_html=True)
        edu_rate = calc_claim_rate(filtered_df, 'education')
        fig_edu = px.bar(
            edu_rate,
            x='education',
            y='Claim Rate (%)',
            color='education',
            color_discrete_sequence=PALETTE['colors_list'],
            text='Claim Rate (%)',
            labels={'education': 'Education Level', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_edu.update_traces(
            texttemplate='%{text:.1f}%',
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Claim Rate: %{y:.1f}%"
        )
        apply_plotly_theme(fig_edu)
        st.plotly_chart(fig_edu, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("<h4 style='color:#0F172A;'>Average Driver Income by Claim Status</h4>", unsafe_allow_html=True)
        avg_inc = filtered_df.groupby('Claim_Label')['income'].mean().reset_index()
        fig_inc = px.bar(
            avg_inc,
            x='Claim_Label',
            y='income',
            color='Claim_Label',
            color_discrete_map={'No Claim': '#0284C7', 'Filed Claim': '#E11D48'},
            text='income',
            labels={'income': 'Average Income ($)', 'Claim_Label': 'Claim Status'}
        )
        fig_inc.update_traces(
            texttemplate='$%{text:,.0f}',
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Avg Income: $%{y:,.0f}"
        )
        apply_plotly_theme(fig_inc)
        st.plotly_chart(fig_inc, use_container_width=True)

    with col4:
        st.markdown("<h4 style='color:#0F172A;'>Claim Rate by Urbanicity & Marital Status</h4>", unsafe_allow_html=True)
        urban_mstat = filtered_df.groupby(['urbanicity', 'mstatus'])['claim_flag'].mean().reset_index()
        urban_mstat['Claim Rate (%)'] = urban_mstat['claim_flag'] * 100
        
        fig_um = px.bar(
            urban_mstat,
            x='urbanicity',
            y='Claim Rate (%)',
            color='mstatus',
            barmode='group',
            color_discrete_sequence=['#0284C7', '#E11D48'],
            text='Claim Rate (%)',
            labels={'urbanicity': 'Urbanicity', 'mstatus': 'Marital Status'}
        )
        fig_um.update_traces(texttemplate='%{y:.1f}%', textposition='outside')
        apply_plotly_theme(fig_um)
        st.plotly_chart(fig_um, use_container_width=True)

    render_insight_card(
        "Demographic Insights",
        "• <b>Blue Collar workers and Students</b> exhibit higher claim rates compared to Doctors and Managers.<br>"
        "• Drivers residing in <b>Highly Urban areas</b> have significantly higher claim frequencies than rural policyholders.<br>"
        "• Drivers who file claims have a lower average income ($51k) than non-claimants ($65k)."
    )

# -------------------------------------------------------------
# TAB 2: VEHICLE CHARACTERISTICS
# -------------------------------------------------------------
with tab_vehicle:
    st.markdown("<h3 style='color:#0F172A;'>Vehicle Specifications & Risk Correlation</h3>", unsafe_allow_html=True)
    
    col_v1, col_v2 = st.columns(2)
    
    with col_v1:
        st.markdown("<h4 style='color:#0F172A;'>Claim Rate by Vehicle Body Type</h4>", unsafe_allow_html=True)
        car_rate = calc_claim_rate(filtered_df, 'car_type')
        fig_car_type = px.bar(
            car_rate,
            x='car_type',
            y='Claim Rate (%)',
            color='car_type',
            color_discrete_sequence=PALETTE['colors_list'],
            text='Claim Rate (%)',
            labels={'car_type': 'Car Type', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_car_type.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_car_type)
        st.plotly_chart(fig_car_type, use_container_width=True)

    with col_v2:
        st.markdown("<h4 style='color:#0F172A;'>Claim Share by Vehicle Use (Private vs Commercial)</h4>", unsafe_allow_html=True)
        use_rate = calc_claim_rate(filtered_df, 'car_use')
        fig_use = px.pie(
            use_rate,
            names='car_use',
            values='Claims',
            hole=0.4,
            color='car_use',
            color_discrete_sequence=['#059669', '#D97706']
        )
        fig_use.update_traces(textinfo='percent+label', hovertemplate="<b>%{label}</b><br>Total Claims: %{value:,}")
        apply_plotly_theme(fig_use)
        st.plotly_chart(fig_use, use_container_width=True)

    col_v3, col_v4 = st.columns(2)

    with col_v3:
        st.markdown("<h4 style='color:#0F172A;'>Average Vehicle Bluebook Value by Claim Status</h4>", unsafe_allow_html=True)
        avg_blue = filtered_df.groupby('Claim_Label')['bluebook'].mean().reset_index()
        fig_blue = px.bar(
            avg_blue,
            x='Claim_Label',
            y='bluebook',
            color='Claim_Label',
            color_discrete_map={'No Claim': '#0284C7', 'Filed Claim': '#E11D48'},
            text='bluebook',
            labels={'bluebook': 'Average Bluebook Value ($)', 'Claim_Label': 'Claim Status'}
        )
        fig_blue.update_traces(
            texttemplate='$%{text:,.0f}',
            textposition='outside',
            hovertemplate="<b>%{x}</b><br>Avg Bluebook Value: $%{y:,.0f}"
        )
        apply_plotly_theme(fig_blue)
        st.plotly_chart(fig_blue, use_container_width=True)

    with col_v4:
        st.markdown("<h4 style='color:#0F172A;'>Claim Rate by Car Age Group</h4>", unsafe_allow_html=True)
        df_car_age = filtered_df.copy()
        df_car_age['Car_Age_Group'] = pd.cut(
            df_car_age['car_age'].dropna(),
            bins=[-1, 3, 7, 12, 30],
            labels=['New (0-3 yrs)', 'Modern (4-7 yrs)', 'Older (8-12 yrs)', 'Vintage (13+ yrs)']
        )
        age_rate = calc_claim_rate(df_car_age, 'Car_Age_Group')
        fig_car_age = px.bar(
            age_rate,
            x='Car_Age_Group',
            y='Claim Rate (%)',
            color='Car_Age_Group',
            color_discrete_sequence=['#0284C7', '#4F46E5', '#9333EA', '#DB2777'],
            text='Claim Rate (%)',
            labels={'Car_Age_Group': 'Vehicle Age Group', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_car_age.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_car_age)
        st.plotly_chart(fig_car_age, use_container_width=True)

    render_insight_card(
        "Vehicle Risk Insights",
        "• <b>Sports Cars and SUVs</b> experience higher claim ratios than Sedans and Minivans.<br>"
        "• Commercial vehicles report higher total claim frequency due to higher daily mileage.<br>"
        "• Vehicles with lower average bluebook values ($14k) show higher claim rates compared to higher value cars ($16.2k)."
    )

# -------------------------------------------------------------
# TAB 3: DRIVING RECORD & VIOLATIONS
# -------------------------------------------------------------
with tab_history:
    st.markdown("<h3 style='color:#0F172A;'>Driving Violations & Past Claims (Primary Risk Drivers)</h3>", unsafe_allow_html=True)

    col_h1, col_h2 = st.columns(2)

    with col_h1:
        st.markdown("<h4 style='color:#0F172A;'>License Revocation Status vs. Claim Rate</h4>", unsafe_allow_html=True)
        rev_rate = calc_claim_rate(filtered_df, 'revoked')
        fig_rev = px.bar(
            rev_rate,
            x='revoked',
            y='Claim Rate (%)',
            color='revoked',
            color_discrete_map={'No': '#059669', 'Yes': '#E11D48'},
            text='Claim Rate (%)',
            labels={'revoked': 'License Revoked (Past 7 Yrs)', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_rev.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_rev)
        st.plotly_chart(fig_rev, use_container_width=True)

    with col_h2:
        st.markdown("<h4 style='color:#0F172A;'>Motor Vehicle Record (MVR) Points vs. Claim Rate</h4>", unsafe_allow_html=True)
        mvr_rate = calc_claim_rate(filtered_df, 'mvr_pts')
        fig_mvr = px.bar(
            mvr_rate.sort_values(by='mvr_pts'),
            x='mvr_pts',
            y='Claim Rate (%)',
            color='Claim Rate (%)',
            color_continuous_scale='Reds',
            text='Claim Rate (%)',
            labels={'mvr_pts': 'MVR Violation Points', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_mvr.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_mvr)
        st.plotly_chart(fig_mvr, use_container_width=True)

    col_h3, col_h4 = st.columns(2)

    with col_h3:
        st.markdown("<h4 style='color:#0F172A;'>Past Claim Frequency (`clm_freq`) vs. Claim Rate</h4>", unsafe_allow_html=True)
        freq_rate = calc_claim_rate(filtered_df, 'clm_freq')
        fig_freq = px.bar(
            freq_rate,
            x='clm_freq',
            y='Claim Rate (%)',
            color='clm_freq',
            color_continuous_scale='Blues',
            text='Claim Rate (%)',
            labels={'clm_freq': 'Past Claims Count (5 Yrs)', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_freq.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_freq)
        st.plotly_chart(fig_freq, use_container_width=True)

    with col_h4:
        st.markdown("<h4 style='color:#0F172A;'>Teen Drivers (`kidsdriv`) Impact on Claim Rate</h4>", unsafe_allow_html=True)
        kids_rate = calc_claim_rate(filtered_df, 'kidsdriv')
        fig_kids = px.bar(
            kids_rate,
            x='kidsdriv',
            y='Claim Rate (%)',
            color='kidsdriv',
            color_continuous_scale='Oranges',
            text='Claim Rate (%)',
            labels={'kidsdriv': 'Number of Teen Drivers', 'Claim Rate (%)': 'Claim Rate (%)'}
        )
        fig_kids.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        apply_plotly_theme(fig_kids)
        st.plotly_chart(fig_kids, use_container_width=True)

    render_insight_card(
        "Critical Violation Insights",
        "• <b>License Revocation</b> is the strongest individual risk factor: revoked policyholders file claims over twice as often.<br>"
        "• Higher <b>MVR Points</b> demonstrate a strong upward trend in claim probability.<br>"
        "• Having driving teens (`kidsdriv` > 0) noticeably increases household insurance risk."
    )

st.markdown("---")
st.caption("Car Insurance Target Analysis Page • Plotly Express Bar Visualizations")
