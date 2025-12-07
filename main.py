from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


# Create a Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"

db = SQLAlchemy(app)

# Create a model

# Create Routes

@app.route("/")
def home():
    return "Hello this is a homepage!"













if __name__ == "__main__":
    app.run(debug = True)
