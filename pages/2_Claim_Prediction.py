import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from ui_theme import inject_custom_css, apply_plotly_theme, render_metric_card, render_insight_card, PALETTE

# 1. Page Config
st.set_page_config(
    page_title="Claim Risk Prediction | ML Model",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Inject CSS
inject_custom_css()

# 3. Load Data & Model
@st.cache_data
def load_resources():
    df = pd.read_csv('cleaned_data.csv')
    return df

@st.cache_resource
def load_ml_model():
    model = joblib.load('rf_model.pkl')
    return model

try:
    df = load_resources()
    model = load_ml_model()
except Exception as e:
    st.error(f"Error loading resources or ML model (`rf_model.pkl`): {e}")
    st.stop()

# 4. Header Banner
st.markdown("""
<div class="hero-container">
    <div class="hero-title">🔮 Machine Learning Claim Risk Predictor</div>
    <div class="hero-subtitle">
        Enter policyholder demographics, vehicle specifications, and driving history parameters below to evaluate 
        the predicted insurance claim risk score using our Random Forest Classifier.
    </div>
</div>
""", unsafe_allow_html=True)

# 5. Input Form Organization
st.markdown("<h3 style='color:#0F172A;'>📋 Policyholder Risk Input Parameters</h3>", unsafe_allow_html=True)

with st.form("prediction_form"):
    col_group1, col_group2, col_group3 = st.columns(3)

    # --- COLUMN 1: DRIVER & DEMOGRAPHICS ---
    with col_group1:
        st.markdown("<h4 style='color:#0369A1;'>👤 Driver Demographics</h4>", unsafe_allow_html=True)
        age = st.number_input('Driver Age', min_value=16, max_value=100, value=45, step=1)
        gender = st.selectbox('Gender', df['gender'].unique())
        mstatus = st.selectbox('Marital Status', df['mstatus'].unique())
        education = st.selectbox('Education Level', df['education'].unique())
        occ_options = ['Professional', 'Blue Collar', 'Manager', 'Clerical', 'Doctor', 'Lawyer', 'Home Maker', 'Student']
        occupation = st.selectbox('Occupation', occ_options)
        parent1 = st.selectbox('Single Parent Status', df['parent1'].unique())

    # --- COLUMN 2: FINANCIAL & VEHICLE ---
    with col_group2:
        st.markdown("<h4 style='color:#0369A1;'>🚘 Vehicle & Financial Specs</h4>", unsafe_allow_html=True)
        car_type = st.selectbox('Car Body Type', df['car_type'].unique())
        car_use = st.selectbox('Vehicle Usage', df['car_use'].unique())
        bluebook = st.number_input('Vehicle Bluebook Value ($)', min_value=500, max_value=100000, value=15000, step=500)
        car_age = st.number_input('Vehicle Age (Years)', min_value=0, max_value=50, value=8, step=1)
        red_car = st.selectbox('Red Vehicle', df['red_car'].unique())
        income = st.number_input('Annual Driver Income ($)', min_value=0, max_value=500000, value=60000, step=1000)
        home_val = st.number_input('Home Property Value ($)', min_value=0, max_value=1000000, value=150000, step=5000)

    # --- COLUMN 3: DRIVING HISTORY & RISK FACTORS ---
    with col_group3:
        st.markdown("<h4 style='color:#0369A1;'>🚨 Driving History & Violations</h4>", unsafe_allow_html=True)
        revoked = st.selectbox('License Revoked (Past 7 Yrs)', df['revoked'].unique())
        mvr_pts = st.number_input('MVR Violation Points', min_value=0, max_value=20, value=1, step=1)
        clm_freq = st.number_input('Claims Filed (Past 5 Yrs)', min_value=0, max_value=10, value=0, step=1)
        oldclaim = st.number_input('Total Past Claim Payout ($)', min_value=0, max_value=100000, value=0, step=500)
        kidsdriv = st.number_input('Teen Drivers in Household', min_value=0, max_value=5, value=0, step=1)
        homekids = st.number_input('Kids at Home', min_value=0, max_value=10, value=0, step=1)
        yoj = st.number_input('Years on Job', min_value=0, max_value=40, value=10, step=1)
        travtime = st.number_input('Daily Commute Time (Mins)', min_value=1, max_value=180, value=30, step=5)
        tif = st.number_input('Policy Time in Force (Yrs)', min_value=1, max_value=30, value=5, step=1)
        urbanicity = st.selectbox('Urbanicity', df['urbanicity'].unique())

    st.markdown("<br>", unsafe_allow_html=True)
    submit_btn = st.form_submit_button("⚡ Predict Insurance Claim Risk", use_container_width=True)

# 6. Prediction Processing & Display
if submit_btn:
    # Build exact input DataFrame expected by model
    input_cols = df.columns.drop('claim_flag')
    input_data = pd.DataFrame([[
        kidsdriv, age, homekids, yoj, income, parent1, home_val, mstatus, gender, 
        education, occupation, travtime, car_use, bluebook, tif, car_type, 
        red_car, oldclaim, clm_freq, revoked, mvr_pts, car_age, urbanicity
    ]], columns=input_cols)

    # Perform Prediction
    try:
        prediction = model.predict(input_data)[0]
        proba = None
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(input_data)[0]

        st.markdown("---")
        st.markdown("<h3 style='color:#0F172A;'>📊 Model Prediction Assessment</h3>", unsafe_allow_html=True)

        res_col1, res_col2 = st.columns([1, 1.2])

        with res_col1:
            if prediction == 1:
                st.markdown("""
                <div class="pred-box-claim">
                    <h2 style="margin:0; font-size: 2rem; color: #9F1239;">🚨 High Risk: Claim Expected</h2>
                    <p style="margin-top: 0.5rem; font-size: 1.1rem; color: #881337;">
                        The model predicts a <b>high probability</b> of an insurance claim being filed.
                    </p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="pred-box-noclaim">
                    <h2 style="margin:0; font-size: 2rem; color: #065F46;">✅ Low Risk: No Claim Expected</h2>
                    <p style="margin-top: 0.5rem; font-size: 1.1rem; color: #064E3B;">
                        The model predicts a <b>low probability</b> of an insurance claim. Standard rates apply.
                    </p>
                </div>
                """, unsafe_allow_html=True)

            if proba is not None:
                claim_prob = proba[1] * 100
                st.markdown("<br>", unsafe_allow_html=True)
                st.metric(
                    label="Estimated Claim Probability",
                    value=f"{claim_prob:.1f}%",
                    delta=f"{claim_prob - 26.6:.1f}% vs Portfolio Average",
                    delta_color="inverse"
                )

        with res_col2:
            if proba is not None:
                st.markdown("<h4 style='color:#0F172A;'>Probability Breakdown</h4>", unsafe_allow_html=True)
                prob_df = pd.DataFrame({
                    'Outcome': ['No Claim (Safe)', 'Claim Filed (Risk)'],
                    'Probability (%)': [proba[0] * 100, proba[1] * 100]
                })
                fig_prob = px.bar(
                    prob_df,
                    x='Outcome',
                    y='Probability (%)',
                    color='Outcome',
                    color_discrete_map={'No Claim (Safe)': '#059669', 'Claim Filed (Risk)': '#E11D48'},
                    text='Probability (%)',
                    labels={'Outcome': 'Claim Status', 'Probability (%)': 'Probability (%)'}
                )
                fig_prob.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
                fig_prob.update_layout(yaxis=dict(range=[0, 100]))
                apply_plotly_theme(fig_prob)
                st.plotly_chart(fig_prob, use_container_width=True)

        # Risk Factors Assessment Summary
        st.markdown("<h4 style='color:#0F172A;'>🔍 Active Risk Factor Flags</h4>", unsafe_allow_html=True)
        risk_flags = []
        if revoked == 'Yes':
            risk_flags.append("🚨 <b>License Revocation:</b> History of license revocation in past 7 years significantly elevates risk.")
        if mvr_pts > 2:
            risk_flags.append(f"⚠️ <b>High MVR Violation Points ({mvr_pts} pts):</b> Driver has accumulated multiple traffic points.")
        if clm_freq > 0:
            risk_flags.append(f"⚠️ <b>Prior Claims History ({clm_freq} claims):</b> Policyholder has filed claims in recent years.")
        if kidsdriv > 0:
            risk_flags.append(f"👨‍👧 <b>Teen Drivers ({kidsdriv} teen(s)):</b> Presence of driving teens increases household risk profile.")
        if urbanicity == 'Highly Urban/ Urban':
            risk_flags.append("🌆 <b>Urban Environment:</b> Living in highly dense urban traffic area increases collision probability.")

        if risk_flags:
            for flag in risk_flags:
                st.markdown(f"<p style='color:#334155;'>• {flag}</p>", unsafe_allow_html=True)
        else:
            st.success("🎉 No major high-risk flags identified for this driver profile!")

    except Exception as err:
        st.error(f"Prediction execution failed: {err}")

st.markdown("---")
st.caption("Car Insurance Claim Prediction Page • Powered by Random Forest Classifier (`rf_model.pkl`)")
