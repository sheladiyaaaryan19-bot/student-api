from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"

db = SQLAlchemy(app)
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    city = db.Column(db.String(100), nullable=False)
with app.app_context():
    db.create_all()
@app.route("/student", methods=["POST"])
def add_student():

    data = request.json

    student = Student(
        name=data["name"],
        age=data["age"],
        city=data["city"]
    )

    db.session.add(student)
    db.session.commit()

    return {
        "message": "Student added successfully"
    }
@app.route("/student", methods=["GET"])
def get_students():

    students = Student.query.all()

    result = []

    for student in students:
        result.append({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "city": student.city
        })

    return result
@app.route("/student/<int:id>", methods=["PUT"])
def update_student(id):

    student = Student.query.get(id)

    if student is None:
        return {
            "error": "Student not found"
        }, 404

    data = request.json

    student.name = data["name"]
    student.age = data["age"]
    student.city = data["city"]

    db.session.commit()

    return {
        "message": "Student updated successfully"
    }
@app.route("/student/<int:id>", methods=["DELETE"])
def delete_student(id):

    student = Student.query.get(id)

    if student is None:
        return {
            "error": "Student not found"
        }, 404

    db.session.delete(student)
    db.session.commit()

    return {
        "message": "Student deleted successfully"
    }    
app.run(host="0.0.0.0", port=5000, debug=True)

