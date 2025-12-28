import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Loan Prediction System",
    page_icon="🏦",
    layout="wide"
)

# LIGHT THEME
st.markdown("""
<style>
.stApp {
    background-color: lightblue;
}
.card {
    background-color: #ffffff;
    padding: 25px;
    border-radius: 12px;
    color: #2c2c2c;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}
h1, h3 {
    color: #1f3c88;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h1 style='text-align:center;'>🏦 Loan Prediction System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#555;'>AI-powered loan approval prediction using Machine Learning</p>",
    unsafe_allow_html=True
)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>📊 Models Used</h3>
        <ul>
            <li>XGBoost</li>
            <li>Random Forest</li>
            <li>Decision Tree</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>⚙️ Features</h3>
        <ul>
            <li>Income & Credit Analysis</li>
            <li>Fast Predictions</li>
            <li>Accurate ML Models</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h3>🎯 Purpose</h3>
        <p>
        Helps financial institutions and users predict
        loan approval efficiently and reliably.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.markdown("<h3>📁 Recent Loan Data Preview</h3>", unsafe_allow_html=True)

try:
    df = pd.read_csv("Loan.csv")
    st.dataframe(df.head(), use_container_width=True)
except:
    st.info("Loan dataset not found.")

st.success("➡️ Use the sidebar to open **Loan Details** and predict loan approval.")
