import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Water Safety Predictor",
    page_icon="💧",
    layout="centered"
)

# --- 1. PROJECT HEADER ---
st.title("💧 Smart Water Quality Risk Predictor")
st.markdown("### AI for Sustainability Internship Project | SDG 6")
st.write("This AI tool helps communities predict water contamination risks based on environmental factors.")

# --- 2. INPUT LAYER (Sidebar) ---
st.sidebar.header("📝 Enter Environmental Data")

# Input: Rainfall
rainfall = st.sidebar.number_input(
    "🌧️ Rainfall in last 24 hours (mm)",
    min_value=0,
    max_value=500,
    value=0,
    help="Heavy rain often causes runoff that contaminates water sources."
)

# Input: Temperature
temperature = st.sidebar.slider(
    "🌡️ Current Temperature (°C)",
    min_value=0,
    max_value=50,
    value=28,
    help="Higher temperatures can speed up bacterial growth."
)

# Input: Water Appearance
water_appearance = st.sidebar.selectbox(
    "👀 Water Appearance",
    ["Clear", "Slightly Cloudy", "Muddy/Brown"],
    help="Visual check of the water source."
)

# --- 3. AI PROCESSING LAYER (The Logic) ---
# We calculate a 'Risk Score' based on the inputs provided.

risk_score = 0  # Start at 0

# Rule 1: Heavy Rain Impact
if rainfall > 50:
    risk_score += 40  # High risk from runoff
elif rainfall > 20:
    risk_score += 20  # Moderate risk

# Rule 2: Temperature Impact
if temperature > 30:
    risk_score += 30  # High bacteria risk
elif temperature > 25:
    risk_score += 10

# Rule 3: Visual Appearance Impact
if water_appearance == "Muddy/Brown":
    risk_score += 50  # Immediate danger sign
elif water_appearance == "Slightly Cloudy":
    risk_score += 20

# Cap the score at 100%
risk_score = min(risk_score, 100)

# --- 4. OUTPUT LAYER (Results) ---
st.divider()
st.subheader("📊 Prediction Results")

# Create two columns for a nice layout
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Calculated Risk Score", value=f"{risk_score}%")

with col2:
    if risk_score > 60:
        st.error("⚠️ HIGH RISK")
        status = "Unsafe"
    elif risk_score > 30:
        st.warning("⚠️ MODERATE RISK")
        status = "Caution"
    else:
        st.success("✅ LOW RISK")
        status = "Safe"

# Display Actionable Advice
st.subheader("🛡️ Recommended Actions")

if status == "Unsafe":
    st.markdown("""
    * **STOP:** Do not drink directly from the tap or well.
    * **ACTION:** Boil water for at least **20 minutes**.
    * **TIP:** Use chlorine tablets if boiling is not possible.
    """)
elif status == "Caution":
    st.markdown("""
    * **WARNING:** Water quality is fluctuating.
    * **ACTION:** Filter the water using a clean cloth or standard filter.
    * **TIP:** Monitor local health announcements.
    """)
else:
    st.markdown("""
    * **STATUS:** Water appears safe based on current factors.
    * **TIP:** Standard hygiene practices are still recommended.
    """)

# --- 5. RESPONSIBLE AI SECTION (Mandatory) ---
st.divider()
st.caption("🤖 **Responsible AI Disclaimer:** This tool uses a rule-based prediction model for educational purposes. It is an estimation tool and does not replace laboratory water testing.")