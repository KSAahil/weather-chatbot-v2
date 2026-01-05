# 🌤️ Weather Chatbot V2 (Weatherstack Edition)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Backend-green)
![API](https://img.shields.io/badge/API-Weatherstack-yellow)

## 📌 Project Overview
This is the second iteration of my intelligent chatbot webhook. While V1 utilized Geopy for coordinate resolution, **Version 2.0** streamlines the process by integrating the **Weatherstack API**.

This architecture allows for direct city-name queries, reducing the number of API calls required to fetch real-time weather data. It is designed to serve as a fulfillment backend for **Dialogflow** agents.

## 🛠️ Tech Stack
* **Framework:** Flask (Python)
* **Data Source:** Weatherstack API (Real-time Meteorological Data)
* **Integration:** JSON Webhook for Dialogflow NLP

## ⚙️ How It Works
1.  **Intent Detection:** The Chatbot (Dialogflow) detects the user's intent and extracts the city name (e.g., "New York").
2.  **API Request:** This Flask server receives the payload and queries Weatherstack directly.
3.  **Data Extraction:** The server parses the JSON response to extract:
    * Temperature (°C)
    * Weather Description (e.g., "Partly Cloudy")
    * Wind Speed
    * Humidity
4.  **Response:** A natural language string is constructed and sent back to the user interface.

## 🚀 How to Run Locally

1.  **Clone the repository**
    ```bash
    git clone https://github.com/KSAahil/weather-chatbot-v2.git
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Server**
    ```bash
    python src/app.py
    ```

## 📂 Directory Structure
```text
├── src/
│   └── app.py           # Application logic
├── requirements.txt     # Dependencies
└── README.md            # Documentation