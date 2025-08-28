
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'dev-secret'  # needed for flash messages

db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    department = db.Column(db.String(100))
    enrollment_date = db.Column(db.Date)

    def __repr__(self):
        return f"<Student {self.name}>"

# Create DB if not exists
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    q = request.args.get('q', '').strip()
    if q:
        like = f"%{q}%"
        students = Student.query.filter(
            (Student.name.ilike(like)) | 
            (Student.email.ilike(like)) | 
            (Student.phone.ilike(like)) | 
            (Student.department.ilike(like))
        ).order_by(Student.id.desc()).all()
    else:
        students = Student.query.order_by(Student.id.desc()).all()
    return render_template('index.html', students=students, q=q)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        department = request.form.get('department', '').strip()
        date_str = request.form.get('enrollment_date', '').strip()
        enrollment_date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else None

        if not name or not email:
            flash('Name and Email are required.', 'danger')
            return redirect(url_for('add_student'))

        s = Student(name=name, email=email, phone=phone, department=department, enrollment_date=enrollment_date)
        try:
            db.session.add(s)
            db.session.commit()
            flash('Student added successfully!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash('Error: make sure email is unique.', 'danger')
            return redirect(url_for('add_student'))
    return render_template('add_student.html')

@app.route('/edit/<int:sid>', methods=['GET', 'POST'])
def edit_student(sid):
    s = Student.query.get_or_404(sid)
    if request.method == 'POST':
        s.name = request.form.get('name', '').strip()
        s.email = request.form.get('email', '').strip()
        s.phone = request.form.get('phone', '').strip()
        s.department = request.form.get('department', '').strip()
        date_str = request.form.get('enrollment_date', '').strip()
        s.enrollment_date = datetime.strptime(date_str, '%Y-%m-%d').date() if date_str else None
        try:
            db.session.commit()
            flash('Student updated.', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            db.session.rollback()
            flash('Error updating student (is email unique?).', 'danger')
            return redirect(url_for('edit_student', sid=sid))
    return render_template('edit_student.html', s=s)

@app.route('/delete/<int:sid>', methods=['POST'])
def delete_student(sid):
    s = Student.query.get_or_404(sid)
    db.session.delete(s)
    db.session.commit()
    flash('Student deleted.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Run on http://127.0.0.1:5000
    app.run(debug=True)
