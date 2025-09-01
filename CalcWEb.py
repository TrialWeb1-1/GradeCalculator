from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_prelim(absences, prelim_exam, quizzes, requirements, recitation):
    if absences >= 4:
        return {"failed": True, "prelim": 0, "pass_req": None, "deans_req": None}
    
    attendance = 100 - (absences * 10)

    class_standing = (0.40 * quizzes) + (0.30 * requirements) + (0.30 * recitation)

    prelim_grade = (0.60 * prelim_exam) + (0.10 * attendance) + (0.30 * class_standing)

    def required_grades(target):
        return (target - (0.20 * prelim_grade)) / 0.80

    passing = required_grades(75)
    deans = required_grades(90)

    return {
        "failed": False,
        "prelim": prelim_grade,
        "pass_req": passing,
        "deans_req": deans
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        try:
            absences = int(request.form["absences"])
            prelim_exam = float(request.form["prelim_exam"])
            quizzes = float(request.form["quizzes"])
            requirements = float(request.form["requirements"])
            recitation = float(request.form["recitation"])
            
            result = calculate_prelim(absences, prelim_exam, quizzes, requirements, recitation)
        except ValueError:
            result = {"error": "Invalid input. Please enter correct values."}
    
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
