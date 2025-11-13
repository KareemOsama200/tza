from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app.models import db, User, Subject, Doctor, Chapter, Lesson, File
from app.forms import SubjectForm, DoctorForm, ChapterForm, LessonForm, ProfileForm
from functools import wraps
import os

bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or (not current_user.is_admin() and not current_user.is_sub_admin()):
            flash('You do not have permission to access this page.', 'danger')
            return redirect(url_for('main.home'))
        return f(*args, **kwargs)
    return decorated_function

@bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    stats = {
        'users': User.query.count(),
        'subjects': Subject.query.count(),
        'lessons': Lesson.query.count()
    }
    return render_template('admin/dashboard.html', stats=stats)

@bp.route('/users')
@login_required
@admin_required
def users():
    all_users = User.query.all()
    return render_template('admin/users.html', users=all_users)

@bp.route('/subjects')
@login_required
@admin_required
def subjects():
    subjects = Subject.query.all()
    return render_template('admin/subjects.html', subjects=subjects)

@bp.route('/subject/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_subject():
    form = SubjectForm()
    if form.validate_on_submit():
        subject = Subject(
            name=form.name.data,
            description=form.description.data,
            created_by=current_user.id
        )
        db.session.add(subject)
        db.session.commit()
        flash('Subject added successfully!', 'success')
        return redirect(url_for('admin.subjects'))
    return render_template('admin/add_subject.html', form=form)

@bp.route('/subject/<int:subject_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_subject(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    form = SubjectForm(obj=subject)
    if form.validate_on_submit():
        subject.name = form.name.data
        subject.description = form.description.data
        db.session.commit()
        flash('Subject updated successfully!', 'success')
        return redirect(url_for('admin.subjects'))
    return render_template('admin/edit_subject.html', form=form, subject=subject)

@bp.route('/subject/<int:subject_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_subject(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    db.session.delete(subject)
    db.session.commit()
    flash('Subject deleted successfully!', 'success')
    return redirect(url_for('admin.subjects'))

@bp.route('/subject/<int:subject_id>/doctors')
@login_required
@admin_required
def doctors(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    return render_template('admin/doctors.html', subject=subject)

@bp.route('/subject/<int:subject_id>/doctor/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_doctor(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    form = DoctorForm()
    if form.validate_on_submit():
        doctor = Doctor(
            name=form.name.data,
            subject_id=subject.id
        )
        db.session.add(doctor)
        db.session.commit()
        flash('Doctor added successfully!', 'success')
        return redirect(url_for('admin.doctors', subject_id=subject.id))
    return render_template('admin/add_doctor.html', form=form, subject=subject)

@bp.route('/doctor/<int:doctor_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    form = DoctorForm(obj=doctor)
    if form.validate_on_submit():
        doctor.name = form.name.data
        db.session.commit()
        flash('Doctor updated successfully!', 'success')
        return redirect(url_for('admin.doctors', subject_id=doctor.subject_id))
    return render_template('admin/edit_doctor.html', form=form, doctor=doctor)

@bp.route('/doctor/<int:doctor_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_doctor(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    subject_id = doctor.subject_id
    db.session.delete(doctor)
    db.session.commit()
    flash('Doctor deleted successfully!', 'success')
    return redirect(url_for('admin.doctors', subject_id=subject_id))

@bp.route('/doctor/<int:doctor_id>/chapters')
@login_required
@admin_required
def chapters(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    return render_template('admin/chapters.html', doctor=doctor)

@bp.route('/doctor/<int:doctor_id>/chapter/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_chapter(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    form = ChapterForm()
    if form.validate_on_submit():
        chapter = Chapter(
            title=form.title.data,
            doctor_id=doctor.id
        )
        db.session.add(chapter)
        db.session.commit()
        flash('Chapter added successfully!', 'success')
        return redirect(url_for('admin.chapters', doctor_id=doctor.id))
    return render_template('admin/add_chapter.html', form=form, doctor=doctor)

@bp.route('/chapter/<int:chapter_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_chapter(chapter_id):
    chapter = Chapter.query.get_or_404(chapter_id)
    form = ChapterForm(obj=chapter)
    if form.validate_on_submit():
        chapter.title = form.title.data
        db.session.commit()
        flash('Chapter updated successfully!', 'success')
        return redirect(url_for('admin.chapters', doctor_id=chapter.doctor_id))
    return render_template('admin/edit_chapter.html', form=form, chapter=chapter)

@bp.route('/chapter/<int:chapter_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_chapter(chapter_id):
    chapter = Chapter.query.get_or_404(chapter_id)
    doctor_id = chapter.doctor_id
    db.session.delete(chapter)
    db.session.commit()
    flash('Chapter deleted successfully!', 'success')
    return redirect(url_for('admin.chapters', doctor_id=doctor_id))

@bp.route('/chapter/<int:chapter_id>/lessons')
@login_required
@admin_required
def lessons(chapter_id):
    chapter = Chapter.query.get_or_404(chapter_id)
    return render_template('admin/lessons.html', chapter=chapter)

@bp.route('/chapter/<int:chapter_id>/lesson/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_lesson(chapter_id):
    chapter = Chapter.query.get_or_404(chapter_id)
    form = LessonForm()
    if form.validate_on_submit():
        lesson = Lesson(
            title=form.title.data,
            video_url=form.video_url.data,
            chapter_id=chapter.id
        )
        db.session.add(lesson)
        db.session.commit()
        
        files = request.files.getlist('files')
        for file in files:
            if file and file.filename:
                filename = secure_filename(file.filename)
                filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                file_record = File(
                    lesson_id=lesson.id,
                    file_name=filename,
                    file_path=filepath,
                    file_type=filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
                )
                db.session.add(file_record)
        
        if form.file_urls.data:
            urls = [url.strip() for url in form.file_urls.data.split('\n') if url.strip()]
            for url in urls:
                filename = url.split('/')[-1].split('?')[0] or 'file'
                file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'url'
                
                file_record = File(
                    lesson_id=lesson.id,
                    file_name=filename,
                    file_path=url,
                    file_type=file_type
                )
                db.session.add(file_record)
        
        db.session.commit()
        flash('Lesson added successfully!', 'success')
        return redirect(url_for('admin.lessons', chapter_id=chapter.id))
    return render_template('admin/add_lesson.html', form=form, chapter=chapter)

@bp.route('/lesson/<int:lesson_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    form = LessonForm(obj=lesson)
    if form.validate_on_submit():
        lesson.title = form.title.data
        lesson.video_url = form.video_url.data
        db.session.commit()
        
        files = request.files.getlist('files')
        for file in files:
            if file and file.filename:
                filename = secure_filename(file.filename)
                filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                file_record = File(
                    lesson_id=lesson.id,
                    file_name=filename,
                    file_path=filepath,
                    file_type=filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
                )
                db.session.add(file_record)
        
        if form.file_urls.data:
            urls = [url.strip() for url in form.file_urls.data.split('\n') if url.strip()]
            for url in urls:
                filename = url.split('/')[-1].split('?')[0] or 'file'
                file_type = filename.rsplit('.', 1)[1].lower() if '.' in filename else 'url'
                
                file_record = File(
                    lesson_id=lesson.id,
                    file_name=filename,
                    file_path=url,
                    file_type=file_type
                )
                db.session.add(file_record)
        
        db.session.commit()
        flash('Lesson updated successfully!', 'success')
        return redirect(url_for('admin.lessons', chapter_id=lesson.chapter_id))
    return render_template('admin/edit_lesson.html', form=form, lesson=lesson)

@bp.route('/lesson/<int:lesson_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    chapter_id = lesson.chapter_id
    db.session.delete(lesson)
    db.session.commit()
    flash('Lesson deleted successfully!', 'success')
    return redirect(url_for('admin.lessons', chapter_id=chapter_id))

@bp.route('/user/<int:user_id>/delete', methods=['POST'])
@login_required
def delete_user(user_id):
    if not current_user.is_admin():
        flash('Only Super Admin can delete users.', 'danger')
        return redirect(url_for('admin.users'))
    
    user = User.query.get_or_404(user_id)
    if user.is_admin():
        flash('Cannot delete Super Admin!', 'danger')
        return redirect(url_for('admin.users'))
    
    db.session.delete(user)
    db.session.commit()
    flash('User deleted successfully!', 'success')
    return redirect(url_for('admin.users'))

@bp.route('/user/<int:user_id>/make_sub_admin', methods=['POST'])
@login_required
def make_sub_admin(user_id):
    if not current_user.is_admin():
        flash('Only Super Admin can assign Sub Admins.', 'danger')
        return redirect(url_for('admin.users'))
    
    user = User.query.get_or_404(user_id)
    user.role = 'sub_admin'
    db.session.commit()
    flash(f'{user.full_name} is now a Sub Admin!', 'success')
    return redirect(url_for('admin.users'))

@bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = ProfileForm(obj=current_user)
    if form.validate_on_submit():
        if form.current_password.data:
            if not current_user.check_password(form.current_password.data):
                flash('Current password is incorrect.', 'danger')
                return redirect(url_for('admin.profile'))
        
        current_user.email = form.email.data
        
        if form.new_password.data:
            current_user.set_password(form.new_password.data)
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('admin.profile'))
    
    return render_template('admin/profile.html', form=form)
