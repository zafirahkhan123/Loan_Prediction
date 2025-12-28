import streamlit as st
import pandas as pd
import numpy as np
import joblib

# page config
st.set_page_config(
    page_title="Loan_Prediction App",
    page_icon="🗃️",
    layout="wide"
    
)
st.markdown("""
            <style>
.stApp {
    background: lightblue;
            }
                              </style>""", unsafe_allow_html=True  )

 
@st.cache_resource
def required_model(model_name):
    if model_name=='XGBoost':
        model=joblib.load('pages\Loan_xgb.joblib')
    elif model_name=='RandomForest':
        model=joblib.load('pages\Loan_Rf.joblib')
    elif model_name=='Decision Tree':
        model=joblib.load('pages\Loan_clf.joblib')
    return model[0]

a = st.sidebar.selectbox('Select Model', ('XGBoost','RandomForest','Decision Tree'))
model = required_model(a)

with st.container():
    st.markdown("""
                 <style>
                label,.stNumberInput label, .stTextInput label {
                color:white;
                font-weight:bold !important;
                font-family:'Segoe UI','Arial','sans-serif';}

                .stSelectbox label {
        color: white !important; }
                </style>

    
                """,unsafe_allow_html=True)

st.write("<h1 style= 'color: white ; text-align: center ; font-family: Ariel' >🗃️ Loan Prediction App</h1>",unsafe_allow_html=True)

# ---- Input UI ----


with st.container():
    st.markdown(""" 
    <div style=" border: 1px solid #ccc; border-radius:10px; margin-bottom:25px; display:inline-block; width:auto;max-width:100% ">
                <h4 style='color:white'>📂 Loan Details</h4>
                """,unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        LoanId = st.text_input("Loan ID")
        gender_option = st.selectbox("Gender", ["Male", "Female"])
        Gender = 1 if gender_option == "Male" else 0

        marital_option = st.selectbox("Marital Status", ["Yes", "No"])
        Married = 1 if marital_option == "Yes" else 0

        employed_option = st.selectbox("Employed", ["Yes", "No"])
        Self_Employed = 1 if employed_option == "Yes" else 0

        ApplicantIncome = st.number_input("Applicant Income", min_value=0)
        Dependents = st.selectbox("Dependents", [0, 1, 2, 3])

        edu_option = st.selectbox("Education", ["Graduate", "Not Graduate"])
        Education = 0 if edu_option == "Graduate" else 1

    with col2:
        CoapplicantIncome = st.number_input("Coapplicant Income", min_value=0)
        LoanAmount = st.number_input("Loan Amount", min_value=0)
        Loan_Amount_Term = st.number_input("Loan Amount Term", min_value=0)
        Credit_History = st.selectbox("Credit History", [1.0, 0.0])

        prop_option = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
        Property_Area = {"Urban":2, "Semiurban":1, "Rural":0}[prop_option]
    st.markdown('</div>',unsafe_allow_html=True)
# Final input order MUST match model training order
input_data = np.array([[Gender, Married, Dependents, Education, Self_Employed,
                        ApplicantIncome, CoapplicantIncome, LoanAmount,
                        Loan_Amount_Term, Credit_History, Property_Area]])

if st.button("Predict"):
    prediction = model.predict(input_data)
    if prediction[0] == 0:
        st.error("❌ The Loan will NOT be Approved")
    else:
        st.success("✔ The Loan will be Approved")
st.caption("© 2025 AI Health Care System |Zafirah Zeeshan")
