import pandas as pd

from analysis import load_data, analyze_weather, analyze_date

from visualization import (
    temperature_graph,
    humidity_graph,
    rainfall_graph
)


def show_statistics(data):

    result = analyze_weather(data)

    print("\n========== WEATHER STATISTICS ==========")

    print(f"Average Temperature : {result['average_temperature']:.2f} °C")
    print(f"Maximum Temperature : {result['maximum_temperature']} °C")
    print(f"Minimum Temperature : {result['minimum_temperature']} °C")
    print(f"Average Humidity    : {result['average_humidity']:.2f} %")
    print(f"Total Rainfall      : {result['total_rainfall']} mm")
    print(f"Maximum Wind Speed  : {result['maximum_wind_speed']} km/h")

    print(
        f"Hottest Day         : "
        f"{result['hottest_day'].strftime('%d-%m-%Y')}"
    )

    print(
        f"Coldest Day         : "
        f"{result['coldest_day'].strftime('%d-%m-%Y')}"
    )

    print(
        f"Highest Rainfall    : "
        f"{result['highest_rainfall_day'].strftime('%d-%m-%Y')}"
    )

    print("========================================")


def show_menu():

    print("\n")
    print("=" * 40)
    print("   WEATHER DATA ANALYSIS SYSTEM")
    print("=" * 40)

    print("1. View Weather Data")
    print("2. Weather Statistics")
    print("3. Temperature Analysis")
    print("4. Humidity Analysis")
    print("5. Rainfall Analysis")
    print("6. Generate All Graphs")
    print("7. Analyze Specific Date")
    print("8. Exit")

    print("=" * 40)


def main():

    data = load_data("data/weather.csv")

    print("\nWeather data loaded successfully!")

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":

            print("\n========== WEATHER DATA ==========")
            print(data.to_string(index=False))

        elif choice == "2":

            show_statistics(data)

        elif choice == "3":

            print("\nOpening Temperature Analysis...")
            temperature_graph(data)

        elif choice == "4":

            print("\nOpening Humidity Analysis...")
            humidity_graph(data)

        elif choice == "5":

            print("\nOpening Rainfall Analysis...")
            rainfall_graph(data)

        elif choice == "6":

            print("\nGenerating all graphs...")

            temperature_graph(data)
            humidity_graph(data)
            rainfall_graph(data)

            print("\nAll graphs generated successfully!")

        elif choice == "7":

            date_input = input(
                "\nEnter date (YYYY-MM-DD): "
            )

            try:

                date = pd.to_datetime(date_input)

                result = analyze_date(data, date)

                if result is None:

                    print("\nNo weather data found for this date.")

                else:

                    print("\n========== WEATHER DETAILS ==========")

                    print(
                        f"Date        : "
                        f"{result['Date'].strftime('%Y-%m-%d')}"
                    )

                    print(
                        f"Temperature : "
                        f"{result['Temperature']} °C"
                    )

                    print(
                        f"Humidity    : "
                        f"{result['Humidity']} %"
                    )

                    print(
                        f"Rainfall    : "
                        f"{result['Rainfall']} mm"
                    )

                    print(
                        f"Wind Speed  : "
                        f"{result['WindSpeed']} km/h"
                    )

                    print("====================================")

            except ValueError:

                print("\nInvalid date format!")
                print("Please use YYYY-MM-DD.")

        elif choice == "8":

            print(
                "\nThank you for using "
                "Weather Data Analysis System!"
            )

            break

        else:

            print(
                "\nInvalid choice! "
                "Please enter a number from 1 to 8."
            )


if __name__ == "__main__":
    main()