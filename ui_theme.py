import streamlit as st
import plotly.express as px

# Custom Color Palette optimized for Light Mode
PALETTE = {
    'primary': '#0284C7',      # Sky Blue
    'secondary': '#4F46E5',    # Indigo
    'accent': '#059669',       # Emerald Green
    'danger': '#E11D48',       # Crimson Rose
    'warning': '#D97706',      # Amber
    'card_bg': '#FFFFFF',      # Card Background
    'text': '#0F172A',          # Main Dark Text
    'muted': '#475569',        # Muted Dark Slate
    'colors_list': ['#0284C7', '#E11D48', '#059669', '#D97706', '#4F46E5', '#9333EA', '#DB2777', '#0D9488']
}

def inject_custom_css():
    """Inject modern light-theme styling into the Streamlit app."""
    css = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            color: #0F172A;
        }

        /* Hero Container (Light Gradient) */
        .hero-container {
            background: linear-gradient(135deg, #F0F9FF 0%, #E0F2FE 50%, #BAE6FD 100%);
            border: 1px solid #7DD3FC;
            padding: 2rem 2rem;
            border-radius: 14px;
            color: #0F172A;
            margin-bottom: 2rem;
            box-shadow: 0 4px 12px rgba(2, 132, 199, 0.08);
        }
        
        .hero-title {
            font-size: 2.2rem;
            font-weight: 700;
            color: #0369A1;
            margin-bottom: 0.5rem;
        }

        .hero-subtitle {
            font-size: 1.05rem;
            color: #334155;
            max-width: 850px;
            line-height: 1.6;
        }

        /* Metric Cards (White card with subtle shadow & border) */
        .metric-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 5px solid #0284C7;
            padding: 1.25rem 1.5rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(2, 132, 199, 0.12);
        }

        .metric-label {
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #475569;
            font-weight: 600;
        }

        .metric-value {
            font-size: 1.9rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0.4rem 0;
        }

        .metric-sub {
            font-size: 0.825rem;
            font-weight: 500;
            color: #0284C7;
        }

        /* Insight Box */
        .insight-card {
            background: #F0F9FF;
            border: 1px solid #7DD3FC;
            border-radius: 10px;
            padding: 1.1rem 1.3rem;
            margin-top: 1rem;
            margin-bottom: 1.5rem;
            color: #0F172A;
        }
        
        .insight-title {
            font-weight: 700;
            color: #0369A1;
            display: flex;
            align-items: center;
            gap: 0.5rem;
            margin-bottom: 0.4rem;
            font-size: 1.05rem;
        }

        /* Styled Sidebar Header */
        .sidebar-header {
            font-size: 1.15rem;
            font-weight: 700;
            color: #0369A1;
            margin-bottom: 1rem;
            padding-bottom: 0.5rem;
            border-bottom: 2px solid #E2E8F0;
        }

        /* Prediction Result Box */
        .pred-box-claim {
            background: #FFF1F2;
            border: 2px solid #F43F5E;
            border-radius: 14px;
            padding: 1.5rem;
            text-align: center;
            color: #881337;
        }

        .pred-box-noclaim {
            background: #ECFDF5;
            border: 2px solid #10B981;
            border-radius: 14px;
            padding: 1.5rem;
            text-align: center;
            color: #064E3B;
        }

        /* Tabs styling adjustment */
        .stTabs [data-baseweb="tab-list"] {
            gap: 8px;
        }

        .stTabs [data-baseweb="tab"] {
            font-weight: 600;
            color: #475569;
            border-radius: 8px 8px 0 0;
            padding: 10px 18px;
        }

        .stTabs [aria-selected="true"] {
            color: #0284C7 !important;
            border-bottom-color: #0284C7 !important;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def apply_plotly_theme(fig):
    """Apply consistent light-mode theme with high-contrast text and wider bars to Plotly figures."""
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", size=13, color="#0F172A"),
        margin=dict(l=35, r=35, t=50, b=45),
        bargap=0.28,        # Makes bars wider and clearer
        bargroupgap=0.12,   # Spacing between grouped bars
        height=400,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.03,
            xanchor="right",
            x=1,
            title_text="",
            font=dict(size=12, color="#0F172A")
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_size=13,
            font_family="Inter, sans-serif",
            font_color="#0F172A"
        )
    )
    fig.update_xaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor="#F1F5F9",
        zeroline=False,
        tickfont=dict(color="#334155", size=12),
        title_font=dict(color="#0F172A", size=13, family="Inter, sans-serif")
    )
    fig.update_yaxes(
        showgrid=True,
        gridwidth=1,
        gridcolor="#F1F5F9",
        zeroline=False,
        tickfont=dict(color="#334155", size=12),
        title_font=dict(color="#0F172A", size=13, family="Inter, sans-serif")
    )
    return fig

def render_metric_card(label, value, subtext="", border_color="#0284C7"):
    """Render a custom HTML metric card."""
    card_html = f"""
    <div class="metric-card" style="border-left-color: {border_color};">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-sub" style="color: {border_color};">{subtext}</div>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def render_insight_card(title, text):
    """Render an analytical insight highlight container."""
    html = f"""
    <div class="insight-card">
        <div class="insight-title">💡 Key Takeaway: {title}</div>
        <div style="line-height: 1.6; color: #334155;">{text}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)
