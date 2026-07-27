# 🚗 Traffic Accident Analysis

## 📌 Project Overview

This project analyzes traffic accident data to identify patterns and contributing factors related to **road conditions, weather, and time of day**.

The project was completed as part of the **PRODIGY InfoTech Data Science Internship – Task 05**.

The analysis uses the US Accidents dataset to explore accident patterns and visualize accident hotspots and contributing factors using Python-based data analysis and visualization techniques.

---

## 🎯 Objective

The main objective of this project is to analyze traffic accident data and identify important patterns related to:

- 🛣️ Road conditions and road features
- 🌦️ Weather conditions
- 🕐 Time of day
- 📅 Day of the week
- 👁️ Visibility
- 🌙 Day and night conditions
- 🚨 Accident severity
- 📍 Geographic accident hotspots
- 🗺️ Accident distribution across different states

The project uses data visualization to make these patterns easier to understand.

---

## 📊 Dataset

The project uses the **US Accidents (March 2023)** dataset.

### Dataset Source

Kaggle:

https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

The dataset contains information about traffic accidents across the United States, including accident severity, time, location, weather conditions, visibility, and road-related features.

### Dataset Features Used

The analysis uses the following important attributes:

- `Severity` – Accident severity level
- `Start_Time` – Accident start date and time
- `Weather_Condition` – Weather condition during the accident
- `Visibility(mi)` – Visibility in miles
- `Start_Lat` – Accident latitude
- `Start_Lng` – Accident longitude
- `State` – US state where the accident occurred
- `Crossing` – Indicates whether a crossing was present
- `Junction` – Indicates whether a junction was present
- `Traffic_Signal` – Indicates whether a traffic signal was present
- `Sunrise_Sunset` – Indicates whether the accident occurred during day or night

---

## 🛠️ Technologies Used

- **Python**
- **Pandas** – Data loading and data preprocessing
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical visualization
- **Folium** – Interactive geographic visualization
- **HeatMap** – Accident hotspot visualization

---

## 📁 Project Structure

```text
PRODIGY_DS_05/
│
├── US_Accidents_march23.csv
├── accident_analysis.py
│
└── output/
    ├── day_night.png
    ├── daywise.png
    ├── hotspot.html
    ├── hourly_accidents.png
    ├── road_features.png
    ├── severity.png
    ├── top_states.png
    ├── visibility.png
    └── weather.png
