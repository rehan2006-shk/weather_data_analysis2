import matplotlib.pyplot as plt

def temperature_graph(data):

    plt.figure(figsize=(10, 5))

    plt.plot(
        data["Date"],
        data["Temperature"],
        marker="o"
    )

    plt.title("Temperature Analysis")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("graphs/temperature.png")
    plt.show()


def humidity_graph(data):

    plt.figure(figsize=(10, 5))

    plt.plot(
        data["Date"],
        data["Humidity"],
        marker="o"
    )

    plt.title("Humidity Analysis")
    plt.xlabel("Date")
    plt.ylabel("Humidity (%)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("graphs/humidity.png")
    plt.show()


def rainfall_graph(data):

    plt.figure(figsize=(10, 5))

    plt.bar(
        data["Date"],
        data["Rainfall"]
    )

    plt.title("Rainfall Analysis")
    plt.xlabel("Date")
    plt.ylabel("Rainfall (mm)")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("graphs/rainfall.png")
    plt.show()