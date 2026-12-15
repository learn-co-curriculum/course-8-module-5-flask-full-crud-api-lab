from flask import Flask, jsonify, request

app = Flask(__name__)


# Event class represents one event.
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}


# In-memory event data.
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# POST /events - Create a new event
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A valid JSON object is required."}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "The event title is required."}), 400

    new_id = max((event.id for event in events), default=0) + 1

    new_event = Event(new_id, title.strip())
    events.append(new_event)

    return jsonify({
        "message": "Event created successfully.",
        "event": new_event.to_dict()
    }), 201


# PATCH /events/<id> - Update an existing event
@app.route("/events/<int:id>", methods=["PATCH"])
def update_event(id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A valid JSON object is required."}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "A non-empty event title is required."}), 400

    event = next((event for event in events if event.id == id), None)

    if event is None:
        return jsonify({"error": f"Event with id {id} was not found."}), 404

    event.title = title.strip()

    return jsonify({
        "message": "Event updated successfully.",
        "event": event.to_dict()
    }), 200


# DELETE /events/<id> - Delete an event
@app.route("/events/<int:id>", methods=["DELETE"])
def delete_event(id):
    event = next((event for event in events if event.id == id), None)

    if event is None:
        return jsonify({"error": f"Event with id {id} was not found."}), 404

    events.remove(event)

    return jsonify({
        "message": "Event deleted successfully.",
        "event": event.to_dict()
    }), 200


if __name__ == "__main__":
    app.run(debug=True)