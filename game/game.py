from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# Every character and their features.
# The picture of each one is in static/images, for example static/images/adam.svg
characters = {
    "Adam":   {"woman": False, "hat": True,  "glasses": False, "jewelry": False, "dark_skin": False, "beard": True,  "scarf": False},
    "Amira":  {"woman": True,  "hat": False, "glasses": True,  "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Bella":  {"woman": True,  "hat": False, "glasses": True,  "jewelry": True,  "dark_skin": False, "beard": False, "scarf": False},
    "Carlos": {"woman": False, "hat": False, "glasses": True,  "jewelry": False, "dark_skin": True,  "beard": True,  "scarf": False},
    "Chloe":  {"woman": True,  "hat": True,  "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": True},
    "Diana":  {"woman": True,  "hat": True,  "glasses": False, "jewelry": True,  "dark_skin": True,  "beard": False, "scarf": False},
    "Ethan":  {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Fatima": {"woman": True,  "hat": False, "glasses": False, "jewelry": True,  "dark_skin": True,  "beard": False, "scarf": False},
    "George": {"woman": False, "hat": True,  "glasses": True,  "jewelry": False, "dark_skin": False, "beard": True,  "scarf": False},
    "Hana":   {"woman": True,  "hat": True,  "glasses": True,  "jewelry": True,  "dark_skin": False, "beard": False, "scarf": False},
    "Henry":  {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": True,  "scarf": True},
    "Jamal":  {"woman": False, "hat": True,  "glasses": False, "jewelry": False, "dark_skin": True,  "beard": True,  "scarf": False},
    "Julia":  {"woman": True,  "hat": False, "glasses": False, "jewelry": True,  "dark_skin": False, "beard": False, "scarf": False},
    "Kevin":  {"woman": False, "hat": False, "glasses": True,  "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Liam":   {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": True,  "scarf": False},
    "Lina":   {"woman": True,  "hat": True,  "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Marcus": {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Maya":   {"woman": True,  "hat": False, "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Noah":   {"woman": False, "hat": False, "glasses": True,  "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Nora":   {"woman": True,  "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Olivia": {"woman": True,  "hat": False, "glasses": True,  "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Omar":   {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": True,  "beard": True,  "scarf": False},
    "Oscar":  {"woman": False, "hat": True,  "glasses": True,  "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Peter":  {"woman": False, "hat": True,  "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
    "Priya":  {"woman": True,  "hat": False, "glasses": True,  "jewelry": True,  "dark_skin": True,  "beard": False, "scarf": False},
    "Quincy": {"woman": False, "hat": True,  "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": False},
    "Rosa":   {"woman": True,  "hat": True,  "glasses": False, "jewelry": True,  "dark_skin": False, "beard": False, "scarf": False},
    "Ryan":   {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": True},
    "Samuel": {"woman": False, "hat": False, "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": True},
    "Sara":   {"woman": True,  "hat": False, "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": True},
    "Tina":   {"woman": True,  "hat": False, "glasses": True,  "jewelry": False, "dark_skin": False, "beard": False, "scarf": True},
    "Tom":    {"woman": False, "hat": False, "glasses": True,  "jewelry": False, "dark_skin": False, "beard": True,  "scarf": True},
    "Uma":    {"woman": True,  "hat": False, "glasses": False, "jewelry": False, "dark_skin": True,  "beard": False, "scarf": True},
    "Vera":   {"woman": True,  "hat": True,  "glasses": True,  "jewelry": False, "dark_skin": False, "beard": False, "scarf": True},
    "Victor": {"woman": False, "hat": True,  "glasses": True,  "jewelry": False, "dark_skin": True,  "beard": False, "scarf": True},
    "Wendy":  {"woman": True,  "hat": True,  "glasses": False, "jewelry": False, "dark_skin": False, "beard": False, "scarf": False},
}

questions = {
    "woman": "Is the person a woman?",
    "hat": "Is the person wearing a hat?",
    "glasses": "Is the person wearing glasses?",
    "jewelry": "Is the person wearing jewelry?",
    "dark_skin": "Does the person have dark skin?",
    "beard": "Does the person have a beard?",
    "scarf": "Is the person wearing a scarf?",
}


def remove_characters(remaining, feature, answer):
    """Keep only the characters that match the answer (True = yes, False = no)."""
    matching = {}
    for name, features in remaining.items():
        if features[feature] == answer:
            matching[name] = features
    return matching


def useful_questions(remaining):
    """Keep only the questions that can still remove somebody."""
    useful = []
    for feature in questions:
        answers = {features[feature] for features in remaining.values()}
        if len(answers) == 2:
            useful.append(feature)
    return useful


@app.route("/")
def home():
    return render_template("index.html", characters=characters, questions=questions)


@app.route("/answer", methods=["POST"])
def answer():
    data = request.get_json()
    print("Received data:", data)
    remaining = {name: characters[name] for name in data["remaining"]}
    remaining = remove_characters(remaining, data["feature"], data["answer"])
    return jsonify(remaining=list(remaining), questions=useful_questions(remaining))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
