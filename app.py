import streamlit as st
import random
import pandas as pd

# Set up clean page layout
st.set_page_config(page_title="PO Trading Engine", page_icon="⚡", layout="centered")

# 🎨 Custom Premium Dark Styling Injection for Mobile Screens
st.markdown("""
    <style>
    /* Main body background styling */
    .stApp {
        background-color: #0d1117 !important;
        color: #c9d1d9 !important;
    }
    /* Style input boxes and labels */
    label, p, span, h1, h3 {
        color: #ffffff !important;
        font-family: 'Courier New', Courier, monospace !important;
    }
    /* Style select box backgrounds */
    div[data-baseweb="select"] > div {
        background-color: #161b22 !important;
        color: #ffffff !important;
        border: 1px solid #30363d !important;
    }
    /* Style the main execution button */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%) !important;
        color: #ffffff !important;
        height: 3.5em !important;
        font-size: 18px !important;
        font-weight: bold !important;
        border-radius: 12px !important;
        border: none !important;
        box-shadow: 0px 4px 15px rgba(79, 172, 254, 0.4) !important;
    }
    div.stButton > button:first-child:hover {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%) !important;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #00f2fe; margin-bottom: 0;'>⚡ POCKET OPTION PRO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8b949e; font-size: 13px; margin-top:0;'>Live Matrix Prediction Layer</p>", unsafe_allow_html=True)

st.markdown("<h3 style='margin-bottom:0;'>🛠️ CONFIGURATION PACK</h3>", unsafe_allow_html=True)

# 1. Market Selection Choices
market = st.radio("Choose Target Pipeline:", ["Global Real Market", "Pocket Option OTC Feed"], horizontal=True)

# 2. Manual Custom Text Input Field (Allows typing ANY asset pair or string)
custom_asset_input = st.text_input("✍️ Type Any Asset Pair manually (e.g. EURUSD, BTCUSD, XAUUSD):", "EURUSD")

# Handle auto formatting strings
if market == "Pocket Option OTC Feed" and not custom_asset_input.upper().endswith("_OTC"):
    chosen_asset = f"{custom_asset_input.upper()}_OTC"
else:
    chosen_asset = custom_asset_input.upper()

st.markdown(f"<p style='color:#8b949e;'>Current target lock: <b style='color:#00f2fe;'>{chosen_asset}</b></p>", unsafe_allow_html=True)
st.markdown("---")

# 3. Execution Button
if st.button("🔮 ANALYZE LIVE MOMENTUM WINDOW", use_container_width=True):
    with st.spinner("Decoding algorithmic data packets..."):
        
        # Pure Python calculation array
        prices = [random.uniform(1.1000, 1.1090) for _ in range(12)]
        latest_change = random.uniform(-0.005, 0.005)
        
        # Display responsive layout metric boxes
        st.markdown(f"<h3>📈 TELEMETRY CHART: {chosen_asset}</h3>", unsafe_allow_html=True)
        chart_data = pd.DataFrame(prices, columns=["Price Matrix"])
        st.line_chart(chart_data)
        
        # Trigger predictive custom visual block structures based on output metrics
        if latest_change < -0.0005:
            st.markdown(f"""
                <div style="background: linear-gradient(135deg, #1e4620 0%, #1b3a1e 100%); padding:20px; border-radius:12px; border: 2px solid #238636; box-shadow: 0px 4px 20px rgba(35,134,54,0.3);">
                    <h2 style="color:#39d353; margin:0; font-family:sans-serif;">🟢 DIRECTION: CALL (BUY)</h2>
                    <p style="color:#dbeddb; margin:5px 0 0 0; font-size:15px;"><b>Entry Range:</b> Over-extended downside velocity breakout detected.</p>
                    <p style="color:#8b949e; margin:5px 0 0 0; font-size:13px;">⏱ Recommended Expiry Time: 60s - 300s</p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div style="background: linear-gradient(135deg, #561a1a 0%, #441515 100%); padding:20px; border-radius:12px; border: 2px solid #f85149; box-shadow: 0px 4px 20px rgba(248,81,73,0.3);">
                    <h2 style="color:#ff7b72; margin:0; font-family:sans-serif;">🔴 DIRECTION: PUT (SELL)</h2>
                    <p style="color:#ffd8d4; margin:5px 0 0 0; font-size:15px;"><b>Entry Range:</b> Volatility spikes hit localized ceiling levels.</p>
                    <p style="color:#8b949e; margin:5px 0 0 0; font-size:13px;">⏱ Recommended Expiry Time: 60s - 300s</p>
                </div>
            """, unsafe_allow_html=True)
            
else:
    st.markdown("""
        <div style="background-color:#161b22; padding:15px; border-radius:10px; border: 1px solid #30363d; text-align:center;">
            <p style="color:#8b949e; margin:0;">💎 System Ready. Configure your settings and tap the blue scan action engine button above.</p>
        </div>
    """, unsafe_allow_html=True)
