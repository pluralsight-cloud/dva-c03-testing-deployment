
import json

from pathlib import Path
from flask import Flask, jsonify
from environs import Env
import serverless_wsgi

import requests
import boto3

env = Env()
env.read_env()

app = Flask(__name__)

app.debug = env.bool("APP_ENV")

# Load application configuration
config_path = Path(__file__).parent / "config.json"

with open(config_path) as file:
    config = json.load(file)


@app.route("/")
def home():

    return jsonify({
        "version": env.str("APP_VERSION"),
        "environment": env.str("APP_ENV"),
        "message": config["MESSAGE"],
        "location": config["LOCATION"]
    })

@app.route("/weather")
def weather():

    response = requests.get(
        config["WEATHER_API"],
        params={
            "latitude": config["LATITUDE"],
            "longitude": config["LONGITUDE"],
            "current": "temperature_2m,relative_humidity_2m,precipitation,weather_code,wind_speed_10m",
            "timezone": "auto"
        }
    )

    return jsonify(response.json())


@app.route("/forecast")
def forecast():

    response = requests.get(
        config["WEATHER_API"],
        params={
            "latitude": config["LATITUDE"],
            "longitude": config["LONGITUDE"],
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto"
        }
    )

    return jsonify(response.json())

# Lambda handler
def lambda_handler(event, context):
    return serverless_wsgi.handle_request(app, event, context)


# Local development
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000
    )
