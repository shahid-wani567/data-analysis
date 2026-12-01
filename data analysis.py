import matplotlib.pyplot as plt

# WEATHER DATASET

days = [
    "Mon", "Tue", "Wed", "Thu",
    "Fri", "Sat", "Sun"
]

temperature = [12, 15, 14, 18, 20, 16, 13]

humidity = [65, 60, 70, 55, 50, 75, 80]

rainfall = [5, 0, 8, 2, 0, 12, 10]

# DISPLAY WEATHER REPORT

print("\n===== WEATHER DATA ANALYSIS =====")

print("\nDaily Weather Report")

for i in range(len(days)):
    print(
        days[i],
        "| Temperature:", temperature[i], "°C",
        "| Humidity:", humidity[i], "%",
        "| Rainfall:", rainfall[i], "mm"
    )

# CALCULATE AVERAGES

average_temperature = sum(temperature) / len(temperature)

average_humidity = sum(humidity) / len(humidity)

total_rainfall = sum(rainfall)

average_rainfall = total_rainfall / len(rainfall)

# FIND HOTTEST AND COLDEST DAYS

hottest_index = temperature.index(max(temperature))

coldest_index = temperature.index(min(temperature))

# FIND MAXIMUM RAINFALL

rainiest_index = rainfall.index(max(rainfall))

# DISPLAY RESULTS

print("\n===== WEATHER SUMMARY =====")

print("Average Temperature:",
      round(average_temperature, 2), "°C")

print("Average Humidity:",
      round(average_humidity, 2), "%")

print("Total Rainfall:", total_rainfall, "mm")

print("Average Rainfall:",
      round(average_rainfall, 2), "mm")

print("\nHottest Day:", days[hottest_index])

print("Highest Temperature:",
      temperature[hottest_index], "°C")

print("\nColdest Day:", days[coldest_index])

print("Lowest Temperature:",
      temperature[coldest_index], "°C")

print("\nRainiest Day:", days[rainiest_index])

print("Highest Rainfall:",
      rainfall[rainiest_index], "mm")

# COUNT RAINY DAYS

rainy_days = 0

for amount in rainfall:
    if amount > 0:
        rainy_days += 1

print("\nNumber of Rainy Days:", rainy_days)

# CREATE WEATHER DASHBOARD

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

fig.suptitle(
    "WEEKLY WEATHER DATA ANALYSIS",
    fontsize=16
)

# GRAPH 1: TEMPERATURE

axes[0, 0].plot(
    days,
    temperature,
    marker="o"
)

axes[0, 0].set_title("Daily Temperature")
axes[0, 0].set_xlabel("Days")
axes[0, 0].set_ylabel("Temperature (°C)")
axes[0, 0].grid(True)

# GRAPH 2: HUMIDITY

axes[0, 1].bar(days, humidity)

axes[0, 1].set_title("Daily Humidity")
axes[0, 1].set_xlabel("Days")
axes[0, 1].set_ylabel("Humidity (%)")

# GRAPH 3: RAINFALL

axes[1, 0].bar(days, rainfall)

axes[1, 0].set_title("Daily Rainfall")
axes[1, 0].set_xlabel("Days")
axes[1, 0].set_ylabel("Rainfall (mm)")

# GRAPH 4: TEMPERATURE DISTRIBUTION

axes[1, 1].hist(
    temperature,
    bins=5,
    edgecolor="black"
)

axes[1, 1].set_title("Temperature Distribution")
axes[1, 1].set_xlabel("Temperature (°C)")
axes[1, 1].set_ylabel("Number of Days")

# DISPLAY AND SAVE DASHBOARD

plt.tight_layout()

plt.savefig("weather_dashboard.png")

plt.show()

print("\nWeather analysis completed successfully!")

print("Dashboard saved as weather_dashboard.png")
