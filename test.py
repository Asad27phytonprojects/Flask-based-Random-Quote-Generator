from flask import Flask, render_template, jsonify, request
import os
import json
import random
import requests
from tqdm import tqdm
import time

app = Flask(__name__)

# File and API setup
file_name = "Names.txt"
Quote_API = "https://dummyjson.com/quotes"


# Create file if not exist
if not os.path.exists(file_name):
    print("File does not exist, creating the file first...")
    for i in tqdm(range(100), desc="Progress", ncols=70):
        time.sleep(0.01)

    # Default user until someone enters their name on the site
    with open(file_name, "w") as f:
        json.dump({"Name": "Guest"}, f)

    print(f"File has been created: {file_name}")


# Read stored name
def get_stored_name():
    try:
        with open(file_name, "r") as f:
            user_data = json.load(f)
            return user_data.get("Name", "Guest")
    except Exception:
        return "Guest"


# Save new name
def save_name(name):
    with open(file_name, "w") as f:
        json.dump({"Name": name}, f)


# Fetch random quote
def get_quote():
    try:
        response = requests.get(Quote_API)
        response.raise_for_status()
        data = response.json()
        quote = random.choice(data["quotes"])
        return {"quote": quote["quote"], "author": quote["author"]}
    except Exception as e:
        return {"quote": f"Error fetching quote: {e}", "author": "System"}


# Home route
@app.route("/")
def home():
    name = get_stored_name()
    return render_template("index.html", name=name)


# Get new quote
@app.route("/get_quote")
def quote_api():
    quote = get_quote()
    return jsonify(quote)


# Save user name (from input box)
@app.route("/save_name", methods=["POST"])
def save_user_name():
    data = request.get_json()
    name = data.get("name")
    if name:
        save_name(name)
        return jsonify({"message": f"Name saved as {name}"})
    return jsonify({"message": "No name provided"}), 400


if __name__ == "__main__":
    app.run(debug=True)
