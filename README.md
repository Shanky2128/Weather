# 🌦️ 5-Day Weather Forecast Dashboard  
Streamlit + RapidAPI + Python

A professional weather forecasting dashboard built using **Streamlit** and powered by the **OpenWeather 5-Day / 3-Hour Forecast API (via RapidAPI)**.

This application allows users to enter latitude and longitude coordinates and visualize weather trends including temperature, humidity, wind speed, and overall forecast conditions.

---

## 🚀 Features

- 📍 Location-based forecast (Latitude & Longitude input)
- 📅 5-Day / 3-Hour interval weather data
- 🌡️ Automatic temperature conversion (Kelvin → Celsius)
- 📊 Temperature trend visualization
- 📈 Key metrics (Average / Max / Min Temperature)
- 💨 Wind speed tracking
- 💧 Humidity monitoring
- 📄 Expandable detailed forecast table
- 🎨 Clean dashboard-style UI layout
- 🔐 Secure API key configuration (recommended)

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Requests
- Pandas
- RapidAPI (OpenWeather API)

---

## 📂 Project Structure

```

weather-forecast-app/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

````

---

# 🧪 Setup Instructions (Step-by-Step)

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/weather-forecast-app.git
cd weather-forecast-app
````

---

## 2️⃣ Create a Virtual Environment (Recommended)

Virtual environments isolate project dependencies.

```bash
python -m venv venv
```

---

## 3️⃣ Activate the Environment

### 🪟 Windows

```bash
venv\Scripts\activate
```

### 🍎 Mac / Linux

```bash
source venv/bin/activate
```

After activation, your terminal should display:

```
(venv)
```

---

## 4️⃣ Install Required Modules

If `requirements.txt` exists:

```bash
pip install -r requirements.txt
```

If not installed yet:

```bash
pip install streamlit requests pandas
```

---



# 🔑 API Configuration

## Step 1: Get API Key

1. Create an account on RapidAPI
2. Subscribe to OpenWeather 5-Day Forecast API
3. Copy your API key

---

## ⚠️ Important: Do NOT Hardcode API Keys

Instead of writing your API key directly inside `app.py`, use environment variables.

---

## 🔐 Set Environment Variable for API Key

### 🪟 Windows

```bash
setx RAPIDAPI_KEY "your_api_key_here"
```

### 🍎 Mac / Linux

```bash
export RAPIDAPI_KEY="your_api_key_here"
```

---

## Modify `app.py` to Use Environment Variable

```python
import os

HEADERS = {
    "x-rapidapi-key": os.getenv("RAPIDAPI_KEY"),
    "x-rapidapi-host": "open-weather13.p.rapidapi.com"
}
```

This prevents exposing secrets on GitHub.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

# 📊 How the Application Works

1. User inputs latitude & longitude.
2. App sends request to OpenWeather API via RapidAPI.
3. JSON response is parsed and normalized.
4. Temperature is converted from Kelvin to Celsius.
5. Weather data is displayed using:

   * Summary metrics
   * Temperature trend line chart
   * Detailed expandable forecast table

```
```

# 🔮 Future Improvements

* 🌤️ Weather condition icons
* 🗺️ Map preview of coordinates
* 📅 Daily aggregated summaries
* 🌙 Light/Dark theme toggle
* ☁️ Deployment on Streamlit Cloud
* 🔐 Streamlit Secrets integration
* 📱 Mobile responsive enhancement

---

# 💡 Learning Outcomes

This project demonstrates:

* API integration using Python
* JSON parsing and data normalization
* Unit conversion logic
* Interactive dashboard development
* UI layout design in Streamlit
* Secure API key handling
* Environment management best practices

---
```

---
