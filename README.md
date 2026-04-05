# 🔋 AeroVolt Analytics

**Open-Source EV Telematics Dashboard**

AeroVolt Analytics is a Python-powered tool designed to help EV owners understand their true vehicle efficiency by merging OBD-II telemetry with real-world environmental data (weather, wind, and elevation).

## 🚀 Project Overview

The goal of this project is to build a predictive model that estimates EV energy consumption ($Wh/km$) based on physics-informed feature engineering and machine learning.

### 🗺️ Project Roadmap

- **Phase 1: Data Ingestion (In Progress)** - Cleaning OBD-II logs and fetching historical weather via OpenWeather API.
- **Phase 2: Feature Engineering** - Calculating aerodynamic drag, rolling resistance, and potential energy changes.
- **Phase 3: Machine Learning** - Training regression models to predict efficiency.
- **Phase 4: Product Prototype** - An interactive Streamlit dashboard for data visualization and range prediction.

## 🛠️ Tech Stack

- **Languages:** Python
- **Data Science:** Pandas, Scikit-Learn / XGBoost
- **API:** OpenWeather (One Call API 3.0)
- **UI:** Streamlit
- **Database:** SQLite / CSV

## 📈 Current Status

We are currently in **Phase 1**, focusing on high-frequency data ingestion and optimized API sampling (resampling data to 10-minute intervals).
