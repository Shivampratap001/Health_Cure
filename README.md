# HealthCure - Maternal Health Risk Predictor

## Overview
HealthCure is an advanced maternal health tracking and risk prediction platform built with Streamlit. The application utilizes machine learning to predicting maternal health risks during pregnancy based on key physiological parameters. Additionally, it offers a real-time data dashboard tracking health achievements across diverse regions.

## Features
- **Pregnancy Risk Prediction**: Uses an ML model to determine whether a pregnancy is at "Low Risk", "Medium Risk", or "High Risk".
  - **Inputs**: Age, Systolic Blood Pressure, Diastolic Blood Pressure, Blood Glucose, Body Temperature, and Heart Rate.
- **Health Dashboard**: An interactive visualizations dashboard presenting a comprehensive view of maternal health achievements across various regions (powered by data.gov.in API). Features bubble and pie charts for insightful data representation.
- **Easy-to-use Interface**: Provides an intuitive navigation sidebar to easily access different functional areas of the tool.

## Technologies Used
- Streamlit & Streamlit Option Menu
- Model/AI: Scikit-learn (Joblib for model loading)
- Data Visualization: Plotly Express
- Data manipulations: Pandas, Numpy

## Setup & Installation

1. Make sure you have Python installed.
2. Install the necessary dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run main.py
   ```

## Directory Structure
- `main.py` - Core Streamlit application.
- `model/` - Contains the trained ML models and scalers.
- `codebase/` - Supplementary codebase components (e.g., `dashboard_graphs.py`).
- `graphics/` - Assets used in the UI.
- `retrain_model.py` - Script intended for retraining the maternal health risk ML model.
