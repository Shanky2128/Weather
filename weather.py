import streamlit as st
import requests
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="5-Day Weather Forecast",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ 5-Day Weather Forecast")

# ---------------- SIDEBAR / LEFT PANEL ----------------
with st.container():
    left, right = st.columns([1, 3])

    with left:
        st.markdown("### 📍 Location")
        latitude = st.text_input("Latitude", "28.65")
        longitude = st.text_input("Longitude", "77.23")

        get_weather = st.button("🔍 Get Forecast", use_container_width=True)

    with right:
        st.markdown(
            """
            <div style="padding:18px; border-radius:12px;
                        background:linear-gradient(135deg,#0f2027,#203a43,#2c5364);
                        color:white;">
                <h3>How this works</h3>
                <p>
                • Enter latitude & longitude<br>
                • Fetches 5-day / 3-hour forecast<br>
                • Converts Kelvin → Celsius<br>
                • Visualizes trends clearly
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# ---------------- API CONFIG ----------------
API_URL = "https://open-weather13.p.rapidapi.com/fivedaysforcast"
HEADERS = {
    "x-rapidapi-key": "YOUR_RAPIDAPI_KEY",
    "x-rapidapi-host": "open-weather13.p.rapidapi.com"
}

# ---------------- FETCH DATA ----------------
if get_weather:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "lang": "EN"
    }

    with st.spinner("Fetching weather data..."):
        response = requests.get(API_URL, headers=HEADERS, params=params)

    if response.status_code != 200:
        st.error("Failed to fetch weather data")
        st.stop()

    data = response.json()

    city = data["city"]

    # ---------------- CITY HEADER ----------------
    st.markdown("---")
    st.subheader(f"📍 {city['name']}, {city['country']}")
    st.caption(
        f"Population: {city['population']} | Timezone: {city['timezone']}"
    )

    # ---------------- PARSE DATA ----------------
    records = []
    for item in data["list"]:
        records.append({
            "Datetime": item["dt_txt"],
            "Temp (°C)": round(item["main"]["temp"] - 273.15, 2),
            "Humidity (%)": item["main"]["humidity"],
            "Condition": item["weather"][0]["description"].title(),
            "Wind (m/s)": item["wind"]["speed"]
        })

    df = pd.DataFrame(records)
    df["Datetime"] = pd.to_datetime(df["Datetime"])

    # ---------------- METRICS ----------------
    c1, c2, c3 = st.columns(3)
    c1.metric("Avg Temp (°C)", round(df["Temp (°C)"].mean(), 1))
    c2.metric("Max Temp (°C)", df["Temp (°C)"].max())
    c3.metric("Min Temp (°C)", df["Temp (°C)"].min())

    # ---------------- CHART ----------------
    st.subheader("📈 Temperature Trend")
    st.line_chart(df.set_index("Datetime")["Temp (°C)"])

    # ---------------- TABLE ----------------
    with st.expander("📄 View Detailed Forecast"):
        st.dataframe(df, use_container_width=True)
