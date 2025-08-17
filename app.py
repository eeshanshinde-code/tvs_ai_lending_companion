import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="TVS AI Lending Companion", layout="wide")

st.title("📊 TVS AI Lending Companion")
st.markdown("A GenAI-powered prototype addressing TVS Capital’s lending challenges.")

# Lead Prioritiser Section
st.header("🔍 Lead Prioritiser")

region = st.selectbox("Region Tier", ["T1", "T2", "T3"])
income = st.selectbox("Income band", ["<20k", "20k-50k", "50k-1L", "1L+"])
whatsapp = st.number_input("WhatsApp replies last 7d", min_value=0, max_value=100, value=3)
app_opens = st.number_input("App opens last 7d", min_value=0, max_value=100, value=5)
missed_calls = st.number_input("Missed calls last 7d", min_value=0, max_value=100, value=2)

if st.button("Prioritise Lead"):
    score = (whatsapp * 2 + app_opens * 3 - missed_calls) + (10 if region == "T2" else 5)
    if income == "<20k":
        score -= 5
    elif income == "1L+":
        score += 5

    st.success(f"✅ Lead Priority Score: {score}")
    if score > 15:
        st.write("🚀 High-priority lead. Immediate follow-up recommended.")
    elif score > 8:
        st.write("⚡ Medium-priority lead. Monitor engagement closely.")
    else:
        st.write("📉 Low-priority lead. Nurture with automation.")
