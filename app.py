import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Gas Turbine Digital Twin", layout="wide")

st.title("⚙️ Hybrid Digital Twin for Gas Turbine Performance & RUL Prediction")
st.markdown("### جامعة النجم الساطع - البريقة | مشروع التخرج")
st.markdown("**الباحث:** شاهين المشاي | **التخصص:** هندسة ميكانيكية (قسم الإنتاج)")

st.sidebar.header("🎛️ لوحة تحكم تشغيل التوربينة")

ambient_temp = st.sidebar.slider("درجة الحرارة المحيطة (°C)", 15.0, 45.0, 25.0)
fuel_flow = st.sidebar.slider("معدل تدفق الوقود (kg/s)", 1.0, 5.0, 2.5)
rotational_speed = st.sidebar.slider("سرعة الدوران (RPM)", 3000, 10000, 6500)

exhaust_temp = ambient_temp + (fuel_flow * 120) - (rotational_speed * 0.001)
power_output = (fuel_flow * 45000) * 0.34 - ((ambient_temp - 25) * 15)
thermal_stress = (exhaust_temp / 600.0) * (rotational_speed / 6500.0)
safety_factor = max(1.1, 3.5 - (thermal_stress * 1.5))
rul_hours = max(100, 5000 - int(thermal_stress * 1200))

col1, col2, col3, col4 = st.columns(4)
col1.metric("درجة حرارة العادم", f"{exhaust_temp:.1f} °C")
col2.metric("القدرة المولدة", f"{power_output:.1f} MW")
col3.metric("معامل الأمان (Factor of Safety)", f"{safety_factor:.2f}")
col4.metric("العمر المتبقي المقدر (RUL)", f"{rul_hours} ساعة")

st.markdown("---")
st.markdown("### 📊 حالة المراقبة والتنبؤ بالانهيار الاستاتيكي")
if safety_factor < 1.5:
    st.error("⚠️ تحذير: إجهادات عالية وتراجع في معامل الأمان!")
else:
    st.success("✅ الحالة المستقرة: التوربينة تعمل ضمن النطاق الآمن.")
