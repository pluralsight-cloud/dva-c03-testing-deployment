import json

from flask import Flask
from environs import Env
import serverless_wsgi

env = Env()

app = Flask(__name__)

app.debug = env.bool("DEBUG")

with open("config.json") as file:
    config = json.load(file)


@app.route("/")
def home():
    return config["MESSAGE"]


def lambda_handler(event, context):
    return serverless_wsgi.handle_request(app, event, context)