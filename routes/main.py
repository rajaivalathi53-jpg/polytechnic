from flask import Blueprint, render_template, Response, request, url_for
from models.portfolio import Skill, Experience, TeachingSubject, Project, GalleryItem, Certificate, Testimonial
from models.settings import SystemSetting

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Fetch data for public portfolio
    skills = Skill.query.order_by(Skill.display_order.asc(), Skill.id.asc()).all()
    experiences = Experience.query.order_by(Experience.id.desc()).all()
    teaching_subjects = TeachingSubject.query.all()
    projects = Project.query.order_by(Project.id.desc()).all()
    gallery_items = GalleryItem.query.order_by(GalleryItem.id.desc()).all()
    certificates = Certificate.query.order_by(Certificate.id.desc()).all()
    testimonials = Testimonial.query.all()
    
    # Settings
    profile_photo = SystemSetting.get_val('profile_photo', '')
    resume_url = SystemSetting.get_val('resume_url', 'Venish.pdf')
    about_text = SystemSetting.get_val('about_text', 'Experienced Polytechnic Lecturer at SCAD Polytechnic College specializing in RDBMS & C Programming.')
    lecturer_name = SystemSetting.get_val('lecturer_name', 'Polytechnic Lecturer')
    college_name = SystemSetting.get_val('college_name', 'SCAD Polytechnic College')
    
    return render_template(
        'index.html',
        skills=skills,
        experiences=experiences,
        teaching_subjects=teaching_subjects,
        projects=projects,
        gallery_items=gallery_items,
        certificates=certificates,
        testimonials=testimonials,
        profile_photo=profile_photo,
        resume_url=resume_url,
        about_text=about_text,
        lecturer_name=lecturer_name,
        college_name=college_name
    )

@main_bp.route('/robots.txt')
def robots():
    content = "User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /login\nSitemap: " + request.url_root + "sitemap.xml"
    return Response(content, mimetype='text/plain')

@main_bp.route('/sitemap.xml')
def sitemap():
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
   <url>
      <loc>{request.url_root}</loc>
      <lastmod>2026-08-05</lastmod>
      <changefreq>weekly</changefreq>
      <priority>1.0</priority>
   </url>
</urlset>"""
    return Response(xml, mimetype='application/xml')
