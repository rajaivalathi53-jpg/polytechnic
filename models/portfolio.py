from datetime import datetime
from models import db

class Skill(db.Model):
    __tablename__ = 'skills'
    
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(50), nullable=False) # Programming, Database, Teaching, Soft Skills
    name = db.Column(db.String(100), nullable=False)
    percentage = db.Column(db.Integer, nullable=False, default=85)
    icon = db.Column(db.String(100), default='fas fa-code')
    display_order = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            'id': self.id,
            'category': self.category,
            'name': self.name,
            'percentage': self.percentage,
            'icon': self.icon,
            'display_order': self.display_order
        }

class Experience(db.Model):
    __tablename__ = 'experience'
    
    id = db.Column(db.Integer, primary_key=True)
    role = db.Column(db.String(100), nullable=False)
    institution = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(100), default='SCAD Polytechnic College')
    start_date = db.Column(db.String(50), nullable=False)
    end_date = db.Column(db.String(50), default='Present')
    description = db.Column(db.Text, nullable=False)
    subjects = db.Column(db.String(200), default='RDBMS, C Programming')
    is_current = db.Column(db.Boolean, default=True)

    def to_dict(self):
        return {
            'id': self.id,
            'role': self.role,
            'institution': self.institution,
            'location': self.location,
            'start_date': self.start_date,
            'end_date': self.end_date,
            'description': self.description,
            'subjects': self.subjects,
            'is_current': self.is_current
        }

class TeachingSubject(db.Model):
    __tablename__ = 'teaching_subjects'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False) # e.g. C Basics, Pointers, SQL, Normalization
    category = db.Column(db.String(50), nullable=False) # C Programming or RDBMS
    description = db.Column(db.Text, nullable=False)
    icon = db.Column(db.String(100), default='fas fa-book')
    tags = db.Column(db.String(200), default='')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'category': self.category,
            'description': self.description,
            'icon': self.icon,
            'tags': self.tags
        }

class Project(db.Model):
    __tablename__ = 'projects'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), nullable=False) # Database, C Language, Student Systems
    description = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.String(200), nullable=False)
    image_url = db.Column(db.String(255), default='')
    demo_url = db.Column(db.String(255), default='#')
    github_url = db.Column(db.String(255), default='#')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'category': self.category,
            'description': self.description,
            'tech_stack': self.tech_stack,
            'image_url': self.image_url,
            'demo_url': self.demo_url,
            'github_url': self.github_url
        }

class GalleryItem(db.Model):
    __tablename__ = 'gallery'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50), default='Academic Events') # Labs, Classroom, Events, Workshops
    image_url = db.Column(db.String(255), default='')
    caption = db.Column(db.String(255), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'category': self.category,
            'image_url': self.image_url,
            'caption': self.caption
        }

class Certificate(db.Model):
    __tablename__ = 'certificates'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    issuer = db.Column(db.String(150), nullable=False)
    issue_date = db.Column(db.String(50), nullable=False)
    image_url = db.Column(db.String(255), default='')
    credential_url = db.Column(db.String(255), default='#')

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'issuer': self.issuer,
            'issue_date': self.issue_date,
            'image_url': self.image_url,
            'credential_url': self.credential_url
        }

class Testimonial(db.Model):
    __tablename__ = 'testimonials'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100), default='Student') # Student, Alumni, Colleague
    department = db.Column(db.String(100), default='Computer Engineering')
    content = db.Column(db.Text, nullable=False)
    avatar_url = db.Column(db.String(255), default='')
    rating = db.Column(db.Integer, default=5)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'role': self.role,
            'department': self.department,
            'content': self.content,
            'avatar_url': self.avatar_url,
            'rating': self.rating
        }
