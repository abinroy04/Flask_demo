from flask import Flask

app = Flask(__name__)           # Create app

@app.route("/")                 # App route definition
def home():
    return "Hello Flask!"

if __name__ == "__main__":
    app.run(debug=True)         # Debug for auto-reload