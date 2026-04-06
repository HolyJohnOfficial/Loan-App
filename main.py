# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 19:06:10 2026

@author: HJNmusicBaby
"""

import streamlit as st

from model_scaler import load_model_and_scaler
from prediction_page import render_prediction_page
from methodology_page import render_methodology_page

def main():
    model, scaler = load_model_and_scaler("Random_Forest.joblib", "scaler.joblib")
    
    if model and scaler:
        st.sidebar.title("Holy Analytics Loan App")
        
        #Radio Button
        #choice = st.sidebar.radio("Go to:",["Predictor", "Methodology"])
        #if choice == "Predictor":
            #render_prediction_page(model, scaler)
        #else:
            #render_methodology_page()
            
        if "page" not in st.session_state:
            st.session_state.page = "Predictor"
            
        if st.sidebar.button("Predictor"):
            st.session_state.page = "Predictor"
            
        if st.sidebar.button("Methodology"):
            st.session_state.page = "Methodology"
            
            
        if st.session_state.page == "Predictor":
            render_prediction_page(model, scaler)
        elif st.session_state.page == "Methodology":
            render_methodology_page()
main()
