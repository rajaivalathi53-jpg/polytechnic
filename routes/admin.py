from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from models import db
from models.portfolio import Skill, Experience, TeachingSubject, Project, GalleryItem, Certificate, Testimonial
from models.contact import ContactMessage
from models.settings import SystemSetting
from utils.auth import admin_required
from utils.helpers import save_uploaded_file, ALLOWED_IMAGE_EXTENSIONS, ALLOWED_DOCUMENT_EXTENSIONS

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
@admin_required
def dashboard():
    skills = Skill.query.all()
    experiences = Experience.query.all()
    teaching_subjects = TeachingSubject.query.all()
    projects = Project.query.all()
    gallery_items = GalleryItem.query.all()
    certificates = Certificate.query.all()
    testimonials = Testimonial.query.all()
    contact_messages = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    
    # Stats
    total_messages = len(contact_messages)
    unread_messages = len([m for m in contact_messages if not m.is_read])
    
    profile_photo = SystemSetting.get_val('profile_photo', '')
    resume_url = SystemSetting.get_val('resume_url', '#')
    about_text = SystemSetting.get_val('about_text', '')
    lecturer_name = SystemSetting.get_val('lecturer_name', 'Polytechnic Lecturer')
    college_name = SystemSetting.get_val('college_name', 'SCAD Polytechnic College')

    return render_template(
        'admin.html',
        skills=skills,
        experiences=experiences,
        teaching_subjects=teaching_subjects,
        projects=projects,
        gallery_items=gallery_items,
        certificates=certificates,
        testimonials=testimonials,
        contact_messages=contact_messages,
        total_messages=total_messages,
        unread_messages=unread_messages,
        profile_photo=profile_photo,
        resume_url=resume_url,
        about_text=about_text,
        lecturer_name=lecturer_name,
        college_name=college_name
    )

# --- Profile & Settings ---
@admin_bp.route('/settings/update', methods=['POST'])
@admin_required
def update_settings():
    lecturer_name = request.form.get('lecturer_name')
    college_name = request.form.get('college_name')
    about_text = request.form.get('about_text')
    
    if lecturer_name: SystemSetting.set_val('lecturer_name', lecturer_name)
    if college_name: SystemSetting.set_val('college_name', college_name)
    if about_text: SystemSetting.set_val('about_text', about_text)

    # Photo Upload
    if 'profile_photo' in request.files:
        file = request.files['profile_photo']
        photo_url = save_uploaded_file(file, 'profile', ALLOWED_IMAGE_EXTENSIONS)
        if photo_url:
            SystemSetting.set_val('profile_photo', photo_url)

    # Resume Upload
    if 'resume_pdf' in request.files:
        file = request.files['resume_pdf']
        resume_path = save_uploaded_file(file, 'resume', ALLOWED_DOCUMENT_EXTENSIONS)
        if resume_path:
            SystemSetting.set_val('resume_url', resume_path)

    flash('Profile settings updated successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Skill Management ---
@admin_bp.route('/skills/add', methods=['POST'])
@admin_required
def add_skill():
    name = request.form.get('name')
    category = request.form.get('category')
    percentage = int(request.form.get('percentage', 85))
    icon = request.form.get('icon', 'fas fa-code')

    if name and category:
        new_skill = Skill(name=name, category=category, percentage=percentage, icon=icon)
        db.session.add(new_skill)
        db.session.commit()
        flash('Skill added successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/skills/delete/<int:id>', methods=['POST'])
@admin_required
def delete_skill(id):
    skill = Skill.query.get_or_404(id)
    db.session.delete(skill)
    db.session.commit()
    flash('Skill deleted successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Experience Management ---
@admin_bp.route('/experience/add', methods=['POST'])
@admin_required
def add_experience():
    role = request.form.get('role')
    institution = request.form.get('institution')
    location = request.form.get('location', 'SCAD Polytechnic College')
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date', 'Present')
    description = request.form.get('description')
    subjects = request.form.get('subjects', 'RDBMS, C Programming')

    if role and institution and description:
        exp = Experience(
            role=role,
            institution=institution,
            location=location,
            start_date=start_date,
            end_date=end_date,
            description=description,
            subjects=subjects
        )
        db.session.add(exp)
        db.session.commit()
        flash('Experience entry added!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/experience/delete/<int:id>', methods=['POST'])
@admin_required
def delete_experience(id):
    exp = Experience.query.get_or_404(id)
    db.session.delete(exp)
    db.session.commit()
    flash('Experience deleted!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Gallery Upload ---
@admin_bp.route('/gallery/add', methods=['POST'])
@admin_required
def add_gallery():
    title = request.form.get('title')
    category = request.form.get('category', 'Academic Events')
    caption = request.form.get('caption', '')
    file = request.files.get('image_file')

    image_url = save_uploaded_file(file, 'gallery', ALLOWED_IMAGE_EXTENSIONS)
    if not image_url:
        image_url = request.form.get('image_url_fallback', '')

    if title and image_url:
        item = GalleryItem(title=title, category=category, caption=caption, image_url=image_url)
        db.session.add(item)
        db.session.commit()
        flash('Gallery image added!', 'success')
    else:
        flash('Image file or valid image URL required.', 'danger')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/gallery/delete/<int:id>', methods=['POST'])
@admin_required
def delete_gallery(id):
    item = GalleryItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    flash('Gallery item deleted!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Certificates Upload ---
@admin_bp.route('/certificates/add', methods=['POST'])
@admin_required
def add_certificate():
    title = request.form.get('title')
    issuer = request.form.get('issuer')
    issue_date = request.form.get('issue_date')
    credential_url = request.form.get('credential_url', '#')
    file = request.files.get('certificate_file')

    image_url = save_uploaded_file(file, 'certificates', ALLOWED_IMAGE_EXTENSIONS)
    if not image_url:
        image_url = request.form.get('image_url_fallback', '')

    if title and issuer and image_url:
        cert = Certificate(title=title, issuer=issuer, issue_date=issue_date, image_url=image_url, credential_url=credential_url)
        db.session.add(cert)
        db.session.commit()
        flash('Certificate added!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/certificates/delete/<int:id>', methods=['POST'])
@admin_required
def delete_certificate(id):
    cert = Certificate.query.get_or_404(id)
    db.session.delete(cert)
    db.session.commit()
    flash('Certificate deleted!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Projects Management ---
@admin_bp.route('/projects/add', methods=['POST'])
@admin_required
def add_project():
    title = request.form.get('title')
    category = request.form.get('category', 'Database')
    description = request.form.get('description')
    tech_stack = request.form.get('tech_stack', 'C, MySQL')
    demo_url = request.form.get('demo_url', '#')
    github_url = request.form.get('github_url', '#')
    file = request.files.get('project_file')

    image_url = save_uploaded_file(file, 'projects', ALLOWED_IMAGE_EXTENSIONS)
    if not image_url:
        image_url = request.form.get('image_url_fallback', '')

    if title and description:
        proj = Project(
            title=title,
            category=category,
            description=description,
            tech_stack=tech_stack,
            image_url=image_url,
            demo_url=demo_url,
            github_url=github_url
        )
        db.session.add(proj)
        db.session.commit()
        flash('Project added successfully!', 'success')
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/projects/delete/<int:id>', methods=['POST'])
@admin_required
def delete_project(id):
    proj = Project.query.get_or_404(id)
    db.session.delete(proj)
    db.session.commit()
    flash('Project deleted!', 'success')
    return redirect(url_for('admin.dashboard'))

# --- Messages Management ---
@admin_bp.route('/messages/read/<int:id>', methods=['POST'])
@admin_required
def toggle_message_read(id):
    msg = ContactMessage.query.get_or_404(id)
    msg.is_read = not msg.is_read
    db.session.commit()
    return jsonify({'success': True, 'is_read': msg.is_read})

@admin_bp.route('/messages/delete/<int:id>', methods=['POST'])
@admin_required
def delete_message(id):
    msg = ContactMessage.query.get_or_404(id)
    db.session.delete(msg)
    db.session.commit()
    flash('Contact message deleted!', 'success')
    return redirect(url_for('admin.dashboard'))
