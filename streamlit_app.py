import math

import streamlit as st

st.set_page_config(page_title="Solar PV + Battery Calculator", page_icon="☀️")

st.title("☀️ Solar PV System and Battery Calculator")
st.write(
    "Estimate solar panel size, battery capacity, and indicative costs based on your daily energy usage."
)

st.header("1) Your energy usage")
col1, col2 = st.columns(2)
with col1:
    daily_load_kwh = st.number_input(
        "Daily electricity use (kWh/day)", min_value=0.1, value=12.0, step=0.1
    )
with col2:
    autonomy_days = st.number_input(
        "Battery backup autonomy (days)", min_value=0.1, value=1.0, step=0.1
    )

st.header("2) Solar assumptions")
col3, col4, col5 = st.columns(3)
with col3:
    peak_sun_hours = st.number_input(
        "Peak sun hours (h/day)", min_value=1.0, max_value=10.0, value=5.0, step=0.1
    )
with col4:
    performance_ratio = st.slider(
        "System performance ratio", min_value=0.50, max_value=0.95, value=0.80, step=0.01
    )
with col5:
    panel_watt = st.number_input(
        "Panel rating (W)", min_value=100, max_value=800, value=450, step=10
    )

st.header("3) Battery assumptions")
col6, col7, col8 = st.columns(3)
with col6:
    battery_voltage = st.selectbox("Battery bank voltage (V)", [12, 24, 48], index=2)
with col7:
    battery_dod = st.slider(
        "Allowed depth of discharge (DoD)",
        min_value=0.30,
        max_value=0.95,
        value=0.80,
        step=0.01,
    )
with col8:
    battery_efficiency = st.slider(
        "Battery round-trip efficiency", min_value=0.70, max_value=0.98, value=0.90, step=0.01
    )

st.header("4) Optional costs")
col9, col10 = st.columns(2)
with col9:
    cost_per_watt = st.number_input(
        "Installed solar cost ($/W)", min_value=0.0, value=1.2, step=0.1
    )
with col10:
    battery_cost_per_kwh = st.number_input(
        "Battery cost ($/kWh)", min_value=0.0, value=250.0, step=10.0
    )

# Calculations
required_pv_kw = daily_load_kwh / (peak_sun_hours * performance_ratio)
required_pv_w = required_pv_kw * 1000
num_panels = math.ceil(required_pv_w / panel_watt)
actual_array_kw = (num_panels * panel_watt) / 1000

required_battery_kwh = (daily_load_kwh * autonomy_days) / (battery_dod * battery_efficiency)
required_battery_ah = (required_battery_kwh * 1000) / battery_voltage

solar_cost = actual_array_kw * 1000 * cost_per_watt
battery_cost = required_battery_kwh * battery_cost_per_kwh
total_cost = solar_cost + battery_cost

st.divider()
st.header("Estimated system size")

m1, m2, m3 = st.columns(3)
m1.metric("PV array size", f"{actual_array_kw:.2f} kW")
m2.metric("Number of panels", f"{num_panels}")
m3.metric("Battery capacity", f"{required_battery_kwh:.2f} kWh")

m4, m5, _ = st.columns(3)
m4.metric("Battery bank capacity", f"{required_battery_ah:.0f} Ah @ {battery_voltage}V")
m5.metric("Total estimated cost", f"${total_cost:,.0f}")

with st.expander("Cost breakdown"):
    st.write(f"- Solar subsystem estimate: **${solar_cost:,.0f}**")
    st.write(f"- Battery subsystem estimate: **${battery_cost:,.0f}**")
    st.write(f"- Total estimate: **${total_cost:,.0f}**")

st.info(
    "These are indicative design-level estimates. Final sizing should include site survey, load profile details, "
    "inverter sizing, local weather data, cable losses, and safety margins.",
    icon="ℹ️",
)
