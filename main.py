import streamlit as st
from streamlit_option_menu import option_menu
import pickle
import warnings
import pandas as pd
import plotly.express as px
from io import StringIO
import requests
import sys
import joblib
import os

# Configure the page - MUST be first
st.set_page_config(page_title="HealthCure", page_icon="✓", layout="wide")

# Get the directory of the current script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SCRIPT_DIR, "model", "finalized_maternal_model.sav")
SCALER_PATH = os.path.join(SCRIPT_DIR, "model", "scaler.sav")
GRAPHICS_DIR = os.path.join(SCRIPT_DIR, "graphics")
PREGNANCY_RISK_IMAGE = os.path.join(GRAPHICS_DIR, "pregnancy_risk_image.jpg")

# Load model and scaler
maternal_model = None
scaler = None

try:
    maternal_model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
except FileNotFoundError as e:
    st.error(f"⚠️ Model file not found at: {MODEL_PATH}")
    st.stop()
except Exception as e:
    st.error(f"⚠️ Error loading model: {str(e)[:200]}")
    st.stop()

from codebase.dashboard_graphs import MaternalHealthDashboard

if maternal_model is None or scaler is None:
    st.error("⚠️ Model or scaler failed to load")
    st.stop()
#fetal_model = pickle.load(open("model/fetal_health_classifier.sav",'rb'))

# sidebar for navigation
with st.sidebar:
    st.title("HealthCure")
    st.write("Welcome to the HealthCure")
    st.write(" Choose an option from the menu below to get started:")

    selected = option_menu('HealthCure',
                          
                          ['About us',
                            'Pregnancy Risk Prediction',
                           'Dashboard'],
                          icons=['chat-square-text','hospital','clipboard-data'],
                          default_index=0)
    
if (selected == 'About us'):
    
    st.title("Welcome to HealthCure")
    st.write("At HealthCure, our mission is to revolutionize healthcare by offering innovative solutions through predictive analysis. "
         "Our platform is specifically designed to address the intricate aspects of maternal and fetal health, providing accurate "
         "predictions and proactive risk management.")
    
    col1, col2= st.columns(2)
    with col1:
        # Section 1: Pregnancy Risk Prediction
        st.header("1. Pregnancy Risk Prediction")
        st.write("Our Pregnancy Risk Prediction feature utilizes advanced algorithms to analyze various parameters, including age, "
                "body sugar levels, blood pressure, and more. By processing this information, we provide accurate predictions of "
                "potential risks during pregnancy.")
        try:
            if os.path.exists(PREGNANCY_RISK_IMAGE):
                st.image(PREGNANCY_RISK_IMAGE, caption="Pregnancy Risk Prediction", width=400)
            else:
                st.warning(f"Image not found at: {PREGNANCY_RISK_IMAGE}")
        except Exception as e:
            st.warning(f"Could not load image: {str(e)}")

    # Section 2: Dashboard
    st.header("2. Dashboard")
    st.write("Our Dashboard provides a user-friendly interface for monitoring and managing health data. It offers a holistic "
            "view of predictive analyses, allowing healthcare professionals and users to make informed decisions. The Dashboard "
            "is designed for ease of use and accessibility.")
    
    # Closing note
    st.write("Thank you for choosing E-Doctor. We are committed to advancing healthcare through technology and predictive analytics. "
            "Feel free to explore our features and take advantage of the insights we provide.")

if (selected == 'Pregnancy Risk Prediction'):
    
    # page title
    st.title('Pregnancy Risk Prediction')
    content = "Predicting the risk in pregnancy involves analyzing several parameters, including age, blood sugar levels, blood pressure, and other relevant factors. By evaluating these parameters, we can assess potential risks and make informed predictions regarding the pregnancy's health"
    st.markdown(f"<div style='white-space: pre-wrap;'><b>{content}</b></div></br>", unsafe_allow_html=True)
    
    # getting the input data from the user
    col1, col2, col3 = st.columns(3)
    
    with col1:
        age = st.text_input('Age of the Person', key = "age")
        
    with col2:
        systolicBP = st.text_input('Systolic BP in mmHg')
    
    with col3:
        diastolicBP = st.text_input('Diastolic BP in mmHg')
    
    with col1:
        BS = st.text_input('Blood glucose in mmol/L')
    
    with col2:
        bodyTemp = st.text_input('Body Temperature in Celsius')

    with col3:
        heartRate = st.text_input('Heart rate in beats per minute')
    
    predicted_risk = None
    # creating a button for Prediction
    with col1:
        if st.button('Predict Pregnancy Risk'):
            try:
                # Convert inputs to float
                input_values = [
                    float(age),
                    float(systolicBP),
                    float(diastolicBP),
                    float(BS),
                    float(bodyTemp),
                    float(heartRate)
                ]
                
                # Scale the input with proper feature names
                input_df = pd.DataFrame([input_values], columns=['Age', 'SystolicBP', 'DiastolicBP', 'BS', 'BodyTemp', 'HeartRate'])
                scaled_input = scaler.transform(input_df)
                
                # Make prediction
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    predicted_risk = maternal_model.predict(scaled_input)[0]
                
                st.subheader("Risk Level:")
                if predicted_risk == "low risk":
                    st.markdown('<p style="font-weight: bold; font-size: 20px; color: green;">✓ Low Risk</p>', unsafe_allow_html=True)
                elif predicted_risk == "mid risk":
                    st.markdown('<p style="font-weight: bold; font-size: 20px; color: orange;">⚠ Medium Risk</p>', unsafe_allow_html=True)
                else:
                    st.markdown('<p style="font-weight: bold; font-size: 20px; color: red;">✗ High Risk</p>', unsafe_allow_html=True)
                    
            except ValueError as e:
                st.error(f"Please enter valid numeric values. Error: {str(e)}")
            except Exception as e:
                st.error(f"Prediction error: {str(e)[:200]}")
                
    with col2:
        if st.button("Clear"): 
            st.rerun()

if (selected == "Dashboard"):
    api_key = "579b464db66ec23bdd00000139b0d95a6ee4441c5f37eeae13f3a0b2"
    api_endpoint = f"https://api.data.gov.in/resource/6d6a373a-4529-43e0-9cff-f39aa8aa5957?api-key={api_key}&format=csv"
    st.header("Dashboard")
    content = "Our interactive dashboard offers a comprehensive visual representation of maternal health achievements across diverse regions. The featured chart provides insights into the performance of each region concerning institutional deliveries compared to their assessed needs. It serves as a dynamic tool for assessing healthcare effectiveness, allowing users to quickly gauge the success of maternal health initiatives."
    st.markdown(f"<div style='white-space: pre-wrap;'><b>{content}</b></div></br>", unsafe_allow_html=True)

    dashboard = MaternalHealthDashboard(api_endpoint)
    
    if dashboard.maternal_health_data is not None:
        try:
            dashboard.create_bubble_chart()
            with st.expander("Show More"):
                content = dashboard.get_bubble_chart_data()
                st.markdown(f"<div style='white-space: pre-wrap;'><b>{content}</b></div>", unsafe_allow_html=True)

            dashboard.create_pie_chart()
            with st.expander("Show More"):
                content = dashboard.get_pie_graph_data()
                st.markdown(f"<div style='white-space: pre-wrap;'><b>{content}</b></div>", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"Error creating charts: {str(e)}")
    else:
        st.warning("Unable to fetch dashboard data. Please check your internet connection and try again.")