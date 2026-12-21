# Practical 22: Weather Prediction using a Simple Probabilistic Model
# Demonstration model with illustrative rules, not a real forecast.

def predict_weather(humidity, temperature):
    if humidity >= 80 and temperature <= 28:
        return "Cloudy or rainy conditions are more likely."
    elif humidity >= 70:
        return "Humid conditions are likely."
    elif humidity < 40 and temperature >= 30:
        return "Hot and dry conditions are likely."
    else:
        return "Moderate weather conditions are likely."

humidity = float(input("Enter humidity (0-100): "))
temperature = float(input("Enter temperature in Celsius: "))

if not 0 <= humidity <= 100:
    print("Invalid humidity. Enter a value from 0 to 100.")
else:
    print("Prediction:", predict_weather(humidity, temperature))
