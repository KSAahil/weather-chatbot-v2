from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Weatherstack API Key
# Note: Ideally, store this in an environment variable for production security.
API_KEY = "291079317548982313364f7b60098f49"
BASE_URL = "http://api.weatherstack.com/current"

@app.route('/', methods=['POST'])
def index():
    try:
        # 1. Parse incoming JSON from Dialogflow
        data = request.get_json()
        source_city = data['queryResult']['parameters']['geo-city']

        # 2. Setup the API parameters
        params = {
            'access_key': API_KEY,
            'query': source_city
        }

        # 3. Fetch data from Weatherstack
        response = requests.get(BASE_URL, params=params)
        api_data = response.json()

        # Check if the API returned an error
        if 'error' in api_data:
            return jsonify({"fulfillmentText": f"Sorry, I couldn't find weather details for {source_city}."})

        # 4. Extract specific data points
        current_weather = api_data['current']
        temp = current_weather['temperature']
        weather_desc = current_weather['weather_descriptions'][0]
        wind_speed = current_weather['wind_speed']
        humidity = current_weather['humidity']

        # 5. Formulate the response
        final_response = (
            f"The weather in {source_city} is {weather_desc} with a temperature of {temp}°C. "
            f"Wind speed is {wind_speed} km/h and humidity is {humidity}%."
        )

        # 6. Return JSON to Dialogflow
        return jsonify({"fulfillmentText": final_response})

    except Exception as e:
        # Fallback for unexpected errors
        return jsonify({"fulfillmentText": "Sorry, I encountered an internal error while checking the weather."})

if __name__ == "__main__":
    app.run(debug=True)