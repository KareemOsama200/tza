from flask import Blueprint, render_template, abort, send_from_directory, redirect
from flask_login import login_required, current_user
from app.models import Subject, Doctor, Chapter, Lesson, File
import os

bp = Blueprint('student', __name__, url_prefix='/student')

@bp.route('/subjects')
@login_required
def subjects():
    subjects = Subject.query.all()
    return render_template('student/subjects.html', subjects=subjects)

@bp.route('/subject/<int:subject_id>/doctors')
@login_required
def doctors(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    return render_template('student/doctors.html', subject=subject)

@bp.route('/doctor/<int:doctor_id>/chapters')
@login_required
def chapters(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    return render_template('student/chapters.html', doctor=doctor)

@bp.route('/lesson/<int:lesson_id>')
@login_required
def lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    return render_template('student/lesson.html', lesson=lesson)

@bp.route('/download/<int:file_id>')
@login_required
def download_file(file_id):
    file = File.query.get_or_404(file_id)
    
    if file.file_path.startswith('http://') or file.file_path.startswith('https://'):
        return redirect(file.file_path)
    else:
        directory = os.path.dirname(file.file_path)
        filename = os.path.basename(file.file_path)
        return send_from_directory(directory, filename, as_attachment=True, download_name=file.file_name)
