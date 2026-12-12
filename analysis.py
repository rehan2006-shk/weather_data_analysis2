import pandas as pd


def load_data(file_path):
    data = pd.read_csv(file_path)
    data["Date"] = pd.to_datetime(data["Date"])
    return data


def analyze_weather(data):

    result = {
        "average_temperature": data["Temperature"].mean(),
        "maximum_temperature": data["Temperature"].max(),
        "minimum_temperature": data["Temperature"].min(),
        "average_humidity": data["Humidity"].mean(),
        "total_rainfall": data["Rainfall"].sum(),
        "maximum_wind_speed": data["WindSpeed"].max()
    }

    hottest_day = data.loc[data["Temperature"].idxmax()]
    coldest_day = data.loc[data["Temperature"].idxmin()]
    rainy_day = data.loc[data["Rainfall"].idxmax()]

    result["hottest_day"] = hottest_day["Date"]
    result["coldest_day"] = coldest_day["Date"]
    result["highest_rainfall_day"] = rainy_day["Date"]

    return result

def analyze_date(data, date):

    selected_data = data[data["Date"] == date]

    if selected_data.empty:
        return None

    return selected_data.iloc[0]