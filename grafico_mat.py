import matplotlib.pyplot as plt

# Sample AQI data for a U.S. city (daily values for one week)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
aqi_values = [45, 60, 82, 110, 95, 130, 150]

# Create the plot
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(days, aqi_values, marker='o', linestyle='-', color='blue', label="Daily AQI")

# Add multiple horizontal lines for AQI categories
ax.axhline(y=50, color='green', linestyle='--', linewidth=1.5, label="Good (50)")
ax.axhline(y=100, color='orange', linestyle='--', linewidth=1.5, label="Moderate (100)")
ax.axhline(y=150, color='red', linestyle='--', linewidth=1.5, label="Unhealthy (150)")

# Add labels and title
ax.set_title("U.S. City Air Quality Index with Threshold Lines", fontsize=14)
ax.set_xlabel("Day of the Week")
ax.set_ylabel("AQI Value")
ax.legend()

# Show the plot
plt.show()