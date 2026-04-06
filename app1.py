import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# PAGE SETUP
# -----------------------------
st.set_page_config(page_title="Smart Helmet System", layout="wide")
st.title("🪖 Smart Helmet Detection System")

# -----------------------------
# CREATE DATA (NO CSV NEEDED)
# -----------------------------
data = {
    "helmet_detected": ["Yes","No","Yes","No","Yes","No","Yes","No"],
    "speed": [45,70,35,80,50,65,40,90],
    "age": [25,22,30,21,28,24,27,23]
}

df = pd.DataFrame(data)

# -----------------------------
# SIDEBAR INPUT
# -----------------------------
st.sidebar.header("🔍 Enter Rider Details")

helmet = st.sidebar.selectbox("Helmet?", ["Yes", "No"])
speed = st.sidebar.slider("Speed", 0, 120, 50)
age = st.sidebar.slider("Age", 18, 60, 25)

# -----------------------------
# ML-LIKE LOGIC
# -----------------------------
score = 0

if helmet == "No":
    score += 50
if speed > 60:
    score += 30
if age < 25:
    score += 20

if score >= 70:
    result = "🚨 High Risk"
elif score >= 40:
    result = "⚠️ Medium Risk"
else:
    result = "✅ Low Risk"

# -----------------------------
# RESULT
# -----------------------------
st.subheader("🚦 Prediction Result")
st.success(result)

# -----------------------------
# SHOW DATA
# -----------------------------
st.subheader("📊 Dataset")
st.dataframe(df)

# -----------------------------
# SUMMARY
# -----------------------------
total = len(df)
helmet_count = len(df[df["helmet_detected"] == "Yes"])
no_helmet = len(df[df["helmet_detected"] == "No"])
avg_speed = np.mean(df["speed"])

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Riders", total)
col2.metric("Helmet Users", helmet_count)
col3.metric("No Helmet", no_helmet)
col4.metric("Avg Speed", round(avg_speed,2))

# -----------------------------
# PIE CHART
# -----------------------------
st.subheader("📈 Helmet Usage")

fig1, ax1 = plt.subplots()
ax1.pie([helmet_count, no_helmet],
        labels=["Helmet","No Helmet"],
        autopct="%1.1f%%")
st.pyplot(fig1)

# -----------------------------
# SCATTER PLOT
# -----------------------------
st.subheader("📉 Speed vs Helmet")

y = np.where(df["helmet_detected"] == "Yes", 1, 0)

fig2, ax2 = plt.subplots()
ax2.scatter(df["speed"], y)
ax2.set_xlabel("Speed")
ax2.set_ylabel("Helmet (1=Yes, 0=No)")

st.pyplot(fig2)