# 🌦️ Weather Report Project

This project uses the OpenWeatherMap API to fetch weather data for a list of cities and summarizes it in CSV, JSON, and a readable text report.

## 📁 Files

- `main.py`: Main script to run the project  
- `utils.py`: Helper functions (reading city list and making API calls)  
- `requirements.txt`: Python packages needed  
- `README.md`: You're reading it!  
- `cities.txt`: Input list of cities  
- `weather_data.csv`: Weather data in tabular format  
- `weather_data.json`: Same data in JSON format  
- `summary_report.txt`: Summary of the weather  

## 🚀 How to Run

1. Install dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. Create a `.env` file and paste your OpenWeatherMap API key:
\`\`\`
API_KEY=your_actual_api_key_here
\`\`\`

3. Add city names to `cities.txt` (one per line).

4. Run the script:
\`\`\`bash
python main.py
\`\`\`

---

✅ Done!