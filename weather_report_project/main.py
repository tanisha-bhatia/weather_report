
import pandas as pd
import json
from utils import read_cities, fetch_weather_data
from dotenv import load_dotenv
import os

# Step 1: Load API Key from .env
load_dotenv(".env")
api_key = os.getenv("API_KEY")

# Step 2: Read city list
city_list = read_cities("cities.txt")

# Step 3: Fetch weather for each city
weather_data = []

for city in city_list:
    data = fetch_weather_data(city, api_key)
    if data:
        weather_data.append(data)

# Step 4: Save to CSV
df = pd.DataFrame(weather_data)
df.to_csv("weather_data.csv", index=False)
print("✅ Data saved to weather_data.csv")

# Step 5: Save to JSON
with open("weather_data.json", "w") as json_file:
    json.dump(weather_data, json_file, indent=4)
print("✅ Data saved to weather_data.json")

# Step 6: Generate summary report
summary_lines = []
summary_lines.append("### Weather Summary Report\n")
summary_lines.append(f"Cities Processed: {len(df)}\n")

# Highest temp
max_temp = df['temperature'].max()
max_temp_city = df.loc[df['temperature'].idxmax()]['city']
summary_lines.append(f"Highest Temperature: {max_temp}°C - {max_temp_city}\n")

# Lowest temp
min_temp = df['temperature'].min()
min_temp_city = df.loc[df['temperature'].idxmin()]['city']
summary_lines.append(f"Lowest Temperature: {min_temp}°C - {min_temp_city}\n")

# Average temp
avg_temp = round(df['temperature'].mean(), 1)
avg_temp_city = df.loc[(df['temperature'] - avg_temp).abs().idxmin()]['city']
summary_lines.append(f"Average Temperature: {avg_temp}°C - {avg_temp_city}\n")

# Weather description summary
clear_count = len(df[df["description"].str.contains("clear", case=False)])
rain_count = len(df[df["description"].str.contains("rain", case=False)])
summary_lines.append(f"\nClear Weather Cities: {clear_count}  Rain in Cities: {rain_count}\n")

# Save summary to file
with open("summary_report.txt", "w") as f:
    f.writelines(summary_lines)

# Print summary
print("\n📊 Weather Summary Report:")
for line in summary_lines:
    print(line.strip())
