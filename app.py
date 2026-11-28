from math import ceil
import time

from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Simulation timings, in seconds
PHASES = [
    ("red", 25),
    ("yellow", 3),
    ("green", 25),
]
CYCLE_LENGTH = sum(duration for _, duration in PHASES)
START_TIME = time.monotonic()


def current_phase():
    elapsed = (time.monotonic() - START_TIME) % CYCLE_LENGTH

    for color, duration in PHASES:
        if elapsed < duration:
            return color, ceil(duration - elapsed)
        elapsed -= duration

    return PHASES[0][0], PHASES[0][1]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/state")
def state():
    color, seconds_remaining = current_phase()
    return jsonify(color=color, seconds_remaining=seconds_remaining)


if __name__ == "__main__":
    app.run(debug=True)
