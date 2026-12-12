document.addEventListener("DOMContentLoaded", function () {

    console.log("WeatherIQ Dashboard loaded successfully.");

    // ==========================================
    // WEATHER DATA FROM FLASK
    // ==========================================

    const chartData = window.weatherChartData;

    if (!chartData) {
        console.warn("Weather chart data not found.");
        return;
    }

    // ==========================================
    // COMMON CHART SETTINGS
    // ==========================================

    const commonOptions = {
        responsive: true,
        maintainAspectRatio: false,

        animation: {
            duration: 1200,
            easing: "easeOutQuart"
        },

        plugins: {
            legend: {
                display: false
            },

            tooltip: {
                enabled: true
            }
        },

        scales: {
            x: {
                ticks: {
                    color: "#8fa3b8",
                    font: {
                        size: 9
                    }
                },

                grid: {
                    color: "rgba(255,255,255,0.05)"
                }
            },

            y: {
                ticks: {
                    color: "#8fa3b8",
                    font: {
                        size: 9
                    }
                },

                grid: {
                    color: "rgba(255,255,255,0.05)"
                }
            }
        }
    };


    // ==========================================
    // TEMPERATURE CHART
    // ==========================================

    const temperatureCanvas =
        document.getElementById("temperatureChart");

    if (temperatureCanvas) {

        new Chart(temperatureCanvas, {

            type: "line",

            data: {
                labels: chartData.dates,

                datasets: [{
                    label: "Temperature",
                    data: chartData.temperature,

                    borderWidth: 2,
                    tension: 0.35,
                    fill: false
                }]
            },

            options: commonOptions
        });
    }


    // ==========================================
    // HUMIDITY CHART
    // ==========================================

    const humidityCanvas =
        document.getElementById("humidityChart");

    if (humidityCanvas) {

        new Chart(humidityCanvas, {

            type: "line",

            data: {
                labels: chartData.dates,

                datasets: [{
                    label: "Humidity",
                    data: chartData.humidity,

                    borderWidth: 2,
                    tension: 0.35,
                    fill: false
                }]
            },

            options: commonOptions
        });
    }


    // ==========================================
    // RAINFALL CHART
    // ==========================================

    const rainfallCanvas =
        document.getElementById("rainfallChart");

    if (rainfallCanvas) {

        new Chart(rainfallCanvas, {

            type: "bar",

            data: {
                labels: chartData.dates,

                datasets: [{
                    label: "Rainfall",
                    data: chartData.rainfall,

                    borderWidth: 1
                }]
            },

            options: commonOptions
        });
    }


    // ==========================================
    // WIND SPEED CHART
    // ==========================================

    const windCanvas =
        document.getElementById("windChart");

    if (windCanvas) {

        new Chart(windCanvas, {

            type: "line",

            data: {
                labels: chartData.dates,

                datasets: [{
                    label: "Wind Speed",
                    data: chartData.wind_speed,

                    borderWidth: 2,
                    tension: 0.35,
                    fill: false
                }]
            },

            options: commonOptions
        });
    }

});

function changeCity(city) {
    window.location.href =
        "{{ url_for('visualization_page') }}?city=" +
        encodeURIComponent(city);
}
data: visualizationData.wind
