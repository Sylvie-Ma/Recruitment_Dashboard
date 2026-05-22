import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Logic Functions ---
def get_risk_score(location, contract_type, profession):
    # Simulated model inference
    p_place = 0.55
    bottlenecks = {}
    
    if contract_type == "Contracting": 
        p_place -= 0.15
        bottlenecks["Contracting Type"] = -0.15
    if location not in ["Den Haag", "Belgium", "Apeldoorn", "Bilthoven"]: 
        p_place -= 0.20
        bottlenecks["Non-Hub Location"] = -0.20
    if profession == "Highly Technical / Rare": 
        p_place -= 0.25
        bottlenecks["Niche Talent Pool"] = -0.25
    
    return round(max(p_place, 0.05), 2), bottlenecks

# --- UI ---
st.set_page_config(page_title="Recruitment Risk Suite", layout="wide")
st.title("🛡️ Predictive Recruitment Risk Diagnostic")

# Sidebar inputs
location = st.sidebar.selectbox("Location", ["Den Haag", "Amsterdam", "Belgium", "Apeldoorn", "Bilthoven"])
contract = st.sidebar.selectbox("Type", ["Permanent Search", "Contracting"])
prof = st.sidebar.selectbox("Profession", ["Admin", "IT Operations", "Highly Technical / Rare"])

if st.sidebar.button("Run Diagnostics"):
    score, bottlenecks = get_risk_score(location, contract, prof)
    
    color = "red" if score < 0.35 else "orange" if score < 0.55 else "green"
    
    st.metric("Placement Success Probability", f"{int(score * 100)}%")
    st.markdown(f"### Risk Level: :{color}[{color.upper()}]")
    
    if bottlenecks:
        st.subheader("📊 Identified Bottlenecks")
        fig, ax = plt.subplots(figsize=(8, 2))
        ax.barh(list(bottlenecks.keys()), list(bottlenecks.values()), color='#ff4b4b')
        st.pyplot(fig)
        
        st.subheader("📋 Action Plan")
        for b in bottlenecks:
            st.warning(f"Address bottleneck: **{b}** - Audit sourcing strategy for this specific constraint.")
    else:
        st.success("No critical bottlenecks detected. Proceed with standard pipeline.")