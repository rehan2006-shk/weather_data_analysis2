from flask import Flask, render_template, request
import pandas as pd
import os
import requests
app = Flask(__name__)


# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(
    BASE_DIR,
    "data",
    "weather.csv"
)


# =========================================================
# LOAD WEATHER DATA
# =========================================================

def load_weather_data():

    try:

        print("Loading CSV from:")
        print(CSV_FILE)

        df = pd.read_csv(CSV_FILE)

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Convert numeric columns
        df["Temperature"] = pd.to_numeric(
            df["Temperature"],
            errors="coerce"
        )

        df["Humidity"] = pd.to_numeric(
            df["Humidity"],
            errors="coerce"
        )

        df["Rainfall"] = pd.to_numeric(
            df["Rainfall"],
            errors="coerce"
        )

        df["WindSpeed"] = pd.to_numeric(
            df["WindSpeed"],
            errors="coerce"
        )

        # Convert Date column
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        df["City"] = df["City"].astype(str).str.strip()

        # Remove invalid rows
        df = df.dropna()

        return df

    except Exception as e:

        print("ERROR LOADING WEATHER DATA:")
        print(e)

        return pd.DataFrame()

def get_live_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "auto"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        return {
            "temperature": data["current"]["temperature_2m"],
            "humidity": data["current"]["relative_humidity_2m"],
            "rainfall": data["current"]["precipitation"],
            "wind_speed": data["current"]["wind_speed_10m"],
            "time": data["current"]["time"]
        }

    except Exception as e:
        print("Weather API Error:", e)
        return None    


# =========================================================
# CREATE CHART DATA
# =========================================================

def create_chart_data(df):

    return {

        "dates":
            df["Date"]
            .dt.strftime("%d %b")
            .tolist(),

        "temperature":
            df["Temperature"]
            .tolist(),

        "humidity":
            df["Humidity"]
            .tolist(),

        "rainfall":
            df["Rainfall"]
            .tolist(),

        "wind_speed":
            df["WindSpeed"]
            .tolist()
    }


# =========================================================
# LANDING PAGE
# =========================================================

@app.route("/")
def landing():

    return render_template(
        "landing.html"
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    df = load_weather_data()

    # If CSV is empty
    if df.empty:

        return render_template(
            "index.html",

            city="",

            weather=None,

            chart_data={
                "dates": [],
                "temperature": [],
                "humidity": [],
                "rainfall": [],
                "wind_speed": []
            }
        )

    # Latest record
    latest = df.iloc[-1]

    # Weather statistics
    weather = {

        "date":
            latest["Date"].strftime("%d %b %Y"),

        "temperature":
            latest["Temperature"],

        "humidity":
            latest["Humidity"],

        "rainfall":
            latest["Rainfall"],

        "wind_speed":
            latest["WindSpeed"],

        "avg_temperature":
            round(
                df["Temperature"].mean(),
                2
            ),

        "max_temperature":
            round(
                df["Temperature"].max(),
                2
            ),

        "min_temperature":
            round(
                df["Temperature"].min(),
                2
            ),

        "avg_humidity":
            round(
                df["Humidity"].mean(),
                2
            ),

        "total_rainfall":
            round(
                df["Rainfall"].sum(),
                2
            ),

        "avg_wind_speed":
            round(
                df["WindSpeed"].mean(),
                2
            ),

        "records":
            len(df)
    }

    # Chart data
    chart_data = create_chart_data(df)

    # City search
    city = request.args.get(
        "city",
        ""
    )

    return render_template(

        "index.html",

        city=city,

        weather=weather,

        chart_data=chart_data
    )


# =========================================================
# WEATHER ANALYSIS
# =========================================================

@app.route("/analysis")
def analysis_page():

    df = load_weather_data()

    if df.empty:

        return render_template(

            "analysis.html",

            weather=None,

            chart_data={
                "dates": [],
                "temperature": [],
                "humidity": [],
                "rainfall": [],
                "wind_speed": []
            }
        )

    weather = {

        "avg_temperature":
            round(
                df["Temperature"].mean(),
                2
            ),

        "max_temperature":
            round(
                df["Temperature"].max(),
                2
            ),

        "min_temperature":
            round(
                df["Temperature"].min(),
                2
            ),

        "avg_humidity":
            round(
                df["Humidity"].mean(),
                2
            ),

        "total_rainfall":
            round(
                df["Rainfall"].sum(),
                2
            ),

        "avg_rainfall":
            round(
                df["Rainfall"].mean(),
                2
            ),

        "avg_wind_speed":
            round(
                df["WindSpeed"].mean(),
                2
            ),

        "max_wind_speed":
            round(
                df["WindSpeed"].max(),
                2
            ),

        "records":
            len(df)
    }

    chart_data = create_chart_data(df)

    return render_template(

        "analysis.html",

        weather=weather,

        chart_data=chart_data
    )


# =========================================================
# FORECAST
# =========================================================

@app.route("/forecast")
def forecast_page():

    return render_template(
        "forecast.html"
    )


# =========================================================
# HISTORICAL DATA
# =========================================================

@app.route("/history")
def history_page():

    df = load_weather_data()

    records = []

    if not df.empty:

        for _, row in df.iterrows():

            records.append({

                "date":
                    row["Date"].strftime(
                        "%d %b %Y"
                    ),

                "temperature":
                    row["Temperature"],

                "humidity":
                    row["Humidity"],

                "rainfall":
                    row["Rainfall"],

                "wind_speed":
                    row["WindSpeed"]
            })

    return render_template(

        "history.html",

        records=records
    )


# =========================================================
# DATA VISUALIZATION
# =========================================================

@app.route("/visualization")
def visualization_page():

    df = load_weather_data()

    if df.empty:
        return render_template(
            "visualization.html",
            cities=[],
            selected_city="",
            chart_data={
                "dates": [],
                "temperature": [],
                "humidity": [],
                "rainfall": [],
                "wind_speed": []
            }
        )

    cities = sorted(df["City"].unique().tolist())

    selected_city = request.args.get("city", cities[0])

    if selected_city not in cities:
        selected_city = cities[0]

    city_df = df[df["City"] == selected_city].copy()

    chart_data = {
        "dates": city_df["Date"].dt.strftime("%d %b").tolist(),
        "temperature": city_df["Temperature"].tolist(),
        "humidity": city_df["Humidity"].tolist(),
        "rainfall": city_df["Rainfall"].tolist(),
        "wind_speed": city_df["WindSpeed"].tolist()
    }

    return render_template(
        "visualization.html",
        cities=cities,
        selected_city=selected_city,
        chart_data=chart_data
    )

# =========================================================
# CITY COMPARISON
# =========================================================

@app.route("/comparison")
def comparison_page():

    return render_template(
        "comparison.html"
    )


# =========================================================
# UPLOAD DATASET
# =========================================================

@app.route("/upload")
def upload_page():

    return render_template(
        "upload.html"
    )


# =========================================================
# AI INSIGHTS
# =========================================================

@app.route("/insights")
def insights_page():

    return render_template(
        "insights.html"
    )


# =========================================================
# REPORTS
# =========================================================

@app.route("/reports")
def reports_page():

    return render_template(
        "reports.html"
    )


# =========================================================
# ABOUT
# =========================================================

@app.route("/about")
def about_page():

    return render_template(
        "about.html"
    )

@app.route("/api-test")
def api_test():

    weather = get_live_weather(
        23.0225,
        72.5714
    )

    return weather

# =========================================================
# RUN FLASK APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )