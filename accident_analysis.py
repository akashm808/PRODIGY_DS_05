import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap
import os

# -----------------------------
# Create output folder
# -----------------------------
os.makedirs("output", exist_ok=True)

# -----------------------------
# Plot style
# -----------------------------
sns.set(style="whitegrid")

# -----------------------------
# Load Dataset
# -----------------------------
print("Loading dataset...")

df = pd.read_csv("US_Accidents_march23.csv")

print("Dataset Loaded Successfully")
print("Shape:", df.shape)

# -----------------------------
# Select Required Columns
# -----------------------------
columns = [
    'Severity',
    'Start_Time',
    'Weather_Condition',
    'Visibility(mi)',
    'Start_Lat',
    'Start_Lng',
    'State',
    'Crossing',
    'Junction',
    'Traffic_Signal',
    'Sunrise_Sunset'
]

df = df[columns]

# -----------------------------
# Remove Missing Values
# -----------------------------
df.dropna(inplace=True)

print("After removing missing values:", df.shape)

# -----------------------------
# Fix Mixed Date Formats
# -----------------------------
print("Converting Start_Time...")

df["Start_Time"] = df["Start_Time"].astype(str)

# Remove nanoseconds if present
df["Start_Time"] = df["Start_Time"].str.replace(
    r"\.\d+",
    "",
    regex=True
)

# Convert safely
df["Start_Time"] = pd.to_datetime(
    df["Start_Time"],
    errors="coerce"
)

# Remove invalid rows
df = df.dropna(subset=["Start_Time"])

print("Date Conversion Completed")

# -----------------------------
# Extract Time Features
# -----------------------------
df["Hour"] = df["Start_Time"].dt.hour
df["Month"] = df["Start_Time"].dt.month
df["Day"] = df["Start_Time"].dt.day_name()

# =====================================================
# 1. Accident Severity
# =====================================================

plt.figure(figsize=(8,5))

sns.countplot(
    x="Severity",
    data=df,
    palette="Set2"
)

plt.title("Accident Severity Distribution")
plt.xlabel("Severity")
plt.ylabel("Number of Accidents")

plt.tight_layout()
plt.savefig("output/severity.png")
plt.show()

# =====================================================
# 2. Top Weather Conditions
# =====================================================

weather = df["Weather_Condition"].value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=weather.values,
    y=weather.index,
    palette="viridis"
)

plt.title("Top 10 Weather Conditions")
plt.xlabel("Number of Accidents")
plt.ylabel("Weather")

plt.tight_layout()
plt.savefig("output/weather.png")
plt.show()

# =====================================================
# 3. Accidents by Hour
# =====================================================

hourly = df["Hour"].value_counts().sort_index()

plt.figure(figsize=(12,5))

sns.lineplot(
    x=hourly.index,
    y=hourly.values,
    marker="o"
)

plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Accidents")

plt.xticks(range(24))

plt.tight_layout()
plt.savefig("output/hourly_accidents.png")
plt.show()

# =====================================================
# 4. Accidents by Day
# =====================================================

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

plt.figure(figsize=(10,5))

sns.countplot(
    x="Day",
    data=df,
    order=day_order,
    palette="coolwarm"
)

plt.title("Accidents by Day of Week")

plt.tight_layout()
plt.savefig("output/daywise.png")
plt.show()

# =====================================================
# 5. Road Features
# =====================================================

road = {
    "Crossing": int(df["Crossing"].sum()),
    "Junction": int(df["Junction"].sum()),
    "Traffic Signal": int(df["Traffic_Signal"].sum())
}

plt.figure(figsize=(8,5))

sns.barplot(
    x=list(road.keys()),
    y=list(road.values()),
    palette="Set1"
)

plt.title("Road Features Near Accidents")

plt.tight_layout()
plt.savefig("output/road_features.png")
plt.show()

# =====================================================
# 6. Visibility Distribution
# =====================================================

plt.figure(figsize=(10,5))

sns.histplot(
    df["Visibility(mi)"],
    bins=40,
    kde=True
)

plt.title("Visibility Distribution")

plt.tight_layout()
plt.savefig("output/visibility.png")
plt.show()

# =====================================================
# 7. Day vs Night
# =====================================================

plt.figure(figsize=(6,5))

sns.countplot(
    x="Sunrise_Sunset",
    data=df,
    palette="pastel"
)

plt.title("Day vs Night Accidents")

plt.tight_layout()
plt.savefig("output/day_night.png")
plt.show()

# =====================================================
# 8. Top States
# =====================================================

top_states = df["State"].value_counts().head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_states.index,
    y=top_states.values,
    palette="magma"
)

plt.title("Top 10 States with Highest Accidents")
plt.xlabel("State")
plt.ylabel("Accidents")

plt.tight_layout()
plt.savefig("output/top_states.png")
plt.show()

# =====================================================
# 9. Accident Hotspot Map
# =====================================================

print("Creating Heatmap...")

sample_size = min(10000, len(df))
sample = df.sample(sample_size, random_state=42)

m = folium.Map(
    location=[39.5, -98.35],
    zoom_start=4
)

HeatMap(
    sample[["Start_Lat", "Start_Lng"]].values,
    radius=8
).add_to(m)

m.save("output/hotspot.html")

print("Heatmap Saved")

# =====================================================
# Summary
# =====================================================

print("\n========== SUMMARY ==========")
print("Total Accidents :", len(df))
print("Unique States   :", df["State"].nunique())

print("\nTop Weather Conditions")
print(df["Weather_Condition"].value_counts().head())

print("\nPeak Accident Hours")
print(hourly.sort_values(ascending=False).head())

print("\nAnalysis Completed Successfully!")
print("All charts are saved in the 'output' folder.")