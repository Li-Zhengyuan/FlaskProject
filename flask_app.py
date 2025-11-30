"""A simple demonstration Flask web application"""
from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    """Display a simple HTML heading on the home page."""
    return "<h1>Hello World :)</h1>"


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    """Greet the user by name."""
    return f"Hello {name}"


def celsius_to_fahrenheit(celsius):
    """Convert Celsius temperature to Fahrenheit."""
    return celsius * 9.0 / 5 + 32


@app.route('/f/<celsius_value>')
def convert_temperature(celsius_value):
    """Convert a Celsius value provided in the URL to Fahrenheit."""
    try:
        celsius = float(celsius_value)
        fahrenheit = celsius_to_fahrenheit(celsius)
        return f"{fahrenheit}"
    except ValueError:
        return "Invalid Celsius value! Please enter a number."


if __name__ == '__main__':
    app.run(debug=True)
