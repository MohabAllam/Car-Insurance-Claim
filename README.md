# Car Insurance Claim Analysis & Risk Prediction Pipeline

An end-to-end Machine Learning and Interactive Web Application for car insurance policyholder analytics, claim risk driver analysis, and real-time claim probability prediction.

---

## Project Overview & Summary

In the car insurance industry, accurately evaluating risk and identifying key drivers of policyholder claims is critical for dynamic underwriting, premium pricing, and loss management. 

This repository provides a complete analytics pipeline and an interactive multi-page dashboard built with **Streamlit**, **Pandas**, **Plotly**, and **Scikit-Learn**. The system performs data preprocessing, cross-validated model tuning, interactive exploratory target analysis, and real-time ML risk predictions.

### Key Objectives
* **Exploratory Risk Driver Analysis:** Determine how demographic factors (age, occupation, income), vehicle specifications (bluebook value, car body type, usage), and driving history (MVR violation points, past claims, revoked status) impact claim rates.
* **Predictive Risk Modeling:** Train and evaluate machine learning models (Random Forest Classifier) using cross-validation and hyperparameter tuning to predict the target variable `claim_flag`.
* **Executive & Operational UI:** Provide a polished web application featuring executive portfolio KPIs, interactive filtered breakdowns, and an operational risk prediction interface for policy evaluation.

---

## Repository Structure

```
Car Insurance Pipeline/
├── Home.py                                                         # Main Streamlit Executive Overview Dashboard
├── ui_theme.py                                                     # Custom UI design system, CSS injection & Plotly theme styling
├── pages/
│   ├── 1_Target_Analysis.py                                        # Interactive Target Risk Analysis Page
│   └── 2_Claim_Prediction.py                                       # Machine Learning Real-Time Risk Predictor Page
├── Car Insurance Preprocessing Pipeline CV + Hyperparameter Tuning.ipynb # ML Pipeline: Preprocessing, CV & Model Tuning
├── Car Insurance Preprocessing Pipeline.ipynb                      # Preprocessing & initial model baseline
├── Car Insurance Preprocessing Original.ipynb                      # Data exploration notebook
├── car_insurance_claim.csv                                         # Raw policyholder dataset
├── cleaned_data.csv                                                # Processed dataset ready for analytics & modeling
├── rf_model.pkl                                                    # Trained Scikit-Learn Random Forest model pipeline
└── requirements.txt                                                # Python dependencies
```

---

## Interactive Streamlit Web Dashboard

The web interface is organized into three dynamic pages using Streamlit's multi-page layout:

### 1. Executive Home Overview (`Home.py`)
* **Executive Metrics:** High-level summary of Total Policyholders, Portfolio Claim Rate (%), Average Vehicle Bluebook Value, and Average Driver Income.
* **Portfolio Visualizations:** Interactive donut charts for claim distribution, bar charts for vehicle types, and income/education breakdowns.
* **Key Risk Takeaways:** Summary highlights of critical risk indicators across the policy portfolio.

### 2. Target Column ('claim_flag') Analysis (`pages/1_Target_Analysis.py`)
* **Multi-Filter Sidebar:** Filter portfolio data by Urbanicity, Vehicle Usage, Education Level, and Gender.
* **Risk Driver Tabs:**
  * **Demographics & Financials:** Analyze claim rates by Occupation, Education, Income bracket, and Marital Status.
  * **Vehicle Specifications:** Evaluate risk across Car Types, Vehicle Usage (Private vs. Commercial), and Bluebook Value ranges.
  * **Driving History & Violations:** Deep dive into high-risk factors such as MVR Violation Points, License Revocation Status, and Past Claim History.

### 3. ML Claim Risk Predictor (`pages/2_Claim_Prediction.py`)
* **Dynamic Input Form:** Comprehensive parameters categorized into Driver Demographics, Vehicle Specs, and Driving Violation History.
* **Real-time Inference:** Uses `rf_model.pkl` to compute the predicted claim risk percentage.
* **Risk Level Classification:** Categorizes policyholders into Low, Moderate, or High Risk, providing automated underwriting recommendations.

---

## Machine Learning & Preprocessing Pipeline

The machine learning workflow documented in `Car Insurance Preprocessing Pipeline CV + Hyperparameter Tuning.ipynb` follows these steps:

1. **Data Preprocessing & Cleaning:**
   * Handled missing values across numerical and categorical features.
   * Cleaned formatting issues (currency symbols `$` and commas in numerical columns like `INCOME`, `HOME_VAL`, `BLUEBOOK`, `OLDCLAIM`).
   * Categorical encoding using target encoding and ordinal encoding for high-cardinality features.
2. **Feature Engineering:**
   * Formatted demographic, financial, vehicle, and driving violation metrics.
3. **Cross-Validation & Hyperparameter Tuning:**
   * Stratified K-Fold Cross-Validation to evaluate model generalization.
   * Grid Search / Randomized Search optimization for Random Forest hyperparameters.
4. **Model Serialization:**
   * Exported the final optimized pipeline to `rf_model.pkl` using `joblib`.

---

## Installation & Setup Guide

Follow these steps to set up the environment and run the application locally:

### 1. Prerequisites
Ensure you have **Python 3.9+** installed on your system.

### 2. Clone / Navigate to the Project Directory
```bash
git clone <repository-url>
cd "Car Insurance Pipeline"
```

### 3. Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
Install all required packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## How to Run the Web Application

Launch the Streamlit dashboard by running:

```bash
streamlit run Home.py
```

Once executed, Streamlit will open the application in your default web browser (typically at `http://localhost:8501`).

---

## Dependencies

The core Python packages used in this project (as listed in `requirements.txt`):

* `streamlit` - Interactive Web Application framework
* `pandas` - Data manipulation and analysis
* `plotly` - Interactive graphical charting
* `scikit-learn` - Machine learning algorithms, pipeline, and evaluation metrics
* `joblib` - Model persistence and serialization
* `category-encoders` - Categorical feature encoding techniques
* `numpy` - Numerical computing
