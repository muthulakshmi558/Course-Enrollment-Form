from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

# Sample courses
COURSES = [
    ("python", "Python Programming"),
    ("js", "JavaScript Essentials"),
    ("datasci", "Data Science"),
    ("webdev", "Web Development"),
]

class EnrollmentForm(FlaskForm):
    student_name = StringField("Student Name", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    course = SelectField("Course", choices=COURSES, validators=[DataRequired()])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=18, max=60, message="Age must be between 18 and 60")])
    submit = SubmitField("Enroll")

@app.route("/", methods=["GET", "POST"])
@app.route("/enroll", methods=["GET", "POST"])
def enroll():
    form = EnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.student_name.data}, you enrolled in {dict(COURSES).get(form.course.data)}", "success")
        return redirect(url_for("enroll"))
    return render_template("enroll.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
