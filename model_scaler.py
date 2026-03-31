# -*- coding: utf-8 -*-
"""
Created on Thu Mar  5 11:16:22 2026

@author: HJNmusicBaby
"""

import joblib
import streamlit as st

def load_model_and_scaler(model_path, scaler_path):
    try:
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        return model, scaler
    except Exception as e:
        st.error(f"There's a problem with the Model or Scaler: {e}.")
        return None, None