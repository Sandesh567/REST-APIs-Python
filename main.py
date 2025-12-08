from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


# Create a Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel.db"

db = SQLAlchemy(app)

# Create a model
class Destination(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    destination = db.Column(db.String(50), nullable = False)
    country = db.Column(db.String(50), nullable = False)
    rating = db.Column(db.Float, nullable = False)

    def to_dict(self):
        return{
                "id":self.id,
                "destination": self.destination,
                "country": self.country,
                "rating ": self.rating
        }
    
# Context 
with app.app_context():
    db.create_all()

# Create Routes
@app.route("/")
def home():
    return jsonify({"message":"Welcome to the Travel API"})

# www.travel.io/destination (all destinations)
@app.route("/destinations", methods =["GET"])
def get_destinations():
    destinations = Destination.query.all()

    return jsonify([destination.to_dict()] for destination in destinations)

# www.travel.io/2 (single destination by id)
@app.route("/destinations/<int:destination_id>", methods=["GET"])
def get_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        return jsonify(destination.to_dict())
    else:
        return jsonify({"error":"destination not found"}), 404 #error

# Post request
@app.route("/destinations", method = ["POST"])
def add_destination():
    data = request.get_json()

    new_destination = Destination(destination=data["destination"],
                                  country = data["country"],
                                  rating = data["rating"]
                                  )

    db.session.add(new_destination) #adding 
    db.session.commit()             # commit after add

    return jsonify(new_destination.to_dict()), 201 #success

# PUT -> Update
@app.route("/destinations/<int:destination_id>", methods=["PUT"])
def update_destination(destination_id):
    data = request.get_json() #will give the data

    destination = Destination.query.get(destination_id)
    if destination:
        destination.destination = data.get("destination", destination.destination)
        destination.country = data.get("country", destination.country)
        destination.rating = data.get("rating", destination.rating)

        db.session.commit()

        return jsonify(destination.to_dict())
    
    else:
        return jsonify({"error":"destination not found"}), 404


# Delete the destination

@app.route("/destination/<int:destination_id>", methods=["DELETE"])
def delete_destination(destination_id):
    destination = Destination.query.get(destination_id)
    if destination:
        db.session.delete(destination)
        db.session.commit()

        return jsonify({"message":"Destination was deleted"})
    
    else:
        return jsonify({"error":"Destination not found"}), 404






if __name__ == "__main__":
    app.run(debug = True)
