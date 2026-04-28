from flask import Flask, render_template, request
import json

app = Flask(__name__)

with open("data/scholarships.json") as f:
    scholarships = json.load(f)

categories = sorted(set([s["category"] for s in scholarships]))
courses = sorted(set([s["course"] for s in scholarships]))
states = sorted(set([s["state"] for s in scholarships]))

@app.route("/", methods=["GET","POST"])
def index():
    results = []
    income = ""
    category = "Any"
    course = "Any"
    state = "Any"

    if request.method == "POST":
        income = int(request.form["income"])
        category = request.form["category"]
        course = request.form["course"]
        state = request.form["state"]

        for s in scholarships:

            if category != "Any" and s["category"] not in [category, "Any"]:
                continue

            if course != "Any" and s["course"] not in [course, "Any"]:
                continue

            if state != "Any" and s["state"] not in [state, "Any"]:
                continue

            if income > s["income_limit"]:
                continue

            results.append(s)

    return render_template(
        "index.html",
        results=results,
        all_scholarships=scholarships,
        categories=categories,
        courses=courses,
        states=states,
        selected_income=income,
        selected_category=category,
        selected_course=course,
        selected_state=state
    )

if __name__ == "__main__":
    app.run(debug=True)