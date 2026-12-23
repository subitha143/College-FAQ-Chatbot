from flask import Flask, render_template, request

app = Flask(__name__)

faqs = {
    "college": "Welcome to Arunachala College of Engineering for Women!",
    "department": "Our department is Artificial Intelligence and Data Science.",
    "courses": "We offer engineering courses.",
    "admission": "Please contact our college admission office.",
    "fees": "Please contact the college office for fee details.",
    "contact": "Please contact the college administration.",
    "principal": "Please contact the college office for principal details.",
    "location": "Our college is located in Tamil Nadu.",
    "library": "Our college has a library for students.",
    "timing": "Please check the college timetable for class timings.",
    "placement": "Our college provides placement guidance for students."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_response():
    user_message = request.form["message"].lower()

    response = "Sorry, I don't know that answer. Please ask another question."

    for key in faqs:
        if key in user_message:
            response = faqs[key]
            break

    return response

if __name__ == "__main__":
    app.run(debug=True)