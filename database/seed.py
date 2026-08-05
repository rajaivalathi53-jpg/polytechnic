import os
import sys

# Add parent directory to path to allow importing app and models
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from models import db
from models.user import User
from models.settings import SystemSetting
from models.portfolio import Skill, Experience, TeachingSubject, Project, GalleryItem, Certificate, Testimonial

def seed_database():
    app = create_app()
    with app.app_context():
        print("Initializing database tables...")
        db.create_all()

        # Check if admin user exists
        if not User.query.filter_by(username='admin').first():
            print("Seeding Admin user (admin / admin123)...")
            admin = User(username='admin', email='admin@scadpoly.ac.in')
            admin.set_password('admin123')
            db.session.add(admin)

        # Seed Settings
        default_settings = {
            'lecturer_name': 'Polytechnic Faculty Lecturer',
            'college_name': 'SCAD Polytechnic College',
            'about_text': 'Dedicated and passionate Polytechnic Lecturer at SCAD Polytechnic College with over 8+ years of academic excellence. Specialized in Relational Database Management Systems (RDBMS) and C Programming. Committed to hands-on practical teaching, equipping diploma engineering students with industry-standard database architecture and core algorithm design skills.',
            'profile_photo': 'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&w=800&q=80',
            'resume_url': '#'
        }
        for k, v in default_settings.items():
            setting = SystemSetting.query.filter_by(key=k).first()
            if not setting:
                db.session.add(SystemSetting(key=k, value=v))
            else:
                setting.value = v

        # Seed Skills
        if Skill.query.count() == 0:
            print("Seeding Skills...")
            skills = [
                Skill(name='C Programming & Algorithms', category='Programming', percentage=95, icon='fas fa-code', display_order=1),
                Skill(name='Data Structures in C', category='Programming', percentage=90, icon='fas fa-network-wired', display_order=2),
                Skill(name='SQL & Relational Databases', category='Database', percentage=98, icon='fas fa-database', display_order=3),
                Skill(name='Database Normalization & ER Modeling', category='Database', percentage=96, icon='fas fa-project-diagram', display_order=4),
                Skill(name='PL/SQL & Stored Procedures', category='Database', percentage=92, icon='fas fa-terminal', display_order=5),
                Skill(name='Practical Lab Demonstration', category='Teaching', percentage=98, icon='fas fa-chalkboard-teacher', display_order=6),
                Skill(name='Curriculum & Syllabus Design', category='Teaching', percentage=92, icon='fas fa-book-open', display_order=7),
                Skill(name='Student Mentorship & Guidance', category='Soft Skills', percentage=96, icon='fas fa-user-graduate', display_order=8),
                Skill(name='Technical Communication', category='Soft Skills', percentage=94, icon='fas fa-comments', display_order=9)
            ]
            db.session.add_all(skills)

        # Seed Experience
        if Experience.query.count() == 0:
            print("Seeding Experience...")
            exps = [
                Experience(
                    role='Senior Lecturer - Department of Computer Engineering',
                    institution='SCAD Polytechnic College',
                    location='Tamil Nadu, India',
                    start_date='2018',
                    end_date='Present',
                    description='Delivering high-impact lectures and practical lab sessions in RDBMS and C Programming for diploma engineering students. Mentoring technical projects, designing curriculum labs, and preparing students for competitive engineering placements.',
                    subjects='RDBMS, C Programming, Data Structures, SQL Lab',
                    is_current=True
                ),
                Experience(
                    role='Assistant Lecturer - Computer Studies',
                    institution='Polytechnic Technical Institute',
                    location='Tamil Nadu, India',
                    start_date='2015',
                    end_date='2018',
                    description='Taught foundational computer science courses, conducted basic programming workshops in C, and supervised database administration lab assignments.',
                    subjects='Basic C Language, Database Concepts, Operating Systems',
                    is_current=False
                )
            ]
            db.session.add_all(exps)

        # Seed Teaching Subjects (12 required)
        if TeachingSubject.query.count() == 0:
            print("Seeding 12 Teaching Expertise topics...")
            topics = [
                TeachingSubject(title='C Basics', category='C Programming', description='Foundations of C syntax, variables, data types, standard I/O, and operator precedence.', icon='fas fa-code', tags='Variables, Types, Syntax'),
                TeachingSubject(title='Pointers', category='C Programming', description='Deep dive into memory addresses, pointer arithmetic, dynamic memory allocation (malloc/free), and call-by-reference.', icon='fas fa-memory', tags='Memory, Addresses, References'),
                TeachingSubject(title='Functions', category='C Programming', description='Modular programming, function definitions, parameters, return values, recursion, and scope rules.', icon='fas fa-cogs', tags='Modular, Recursion, Parameters'),
                TeachingSubject(title='Arrays', category='C Programming', description='Single and multidimensional arrays, string manipulation, vector searching, and sorting algorithms.', icon='fas fa-th', tags='Arrays, Matrices, Strings'),
                TeachingSubject(title='Structures', category='C Programming', description='Custom data types using struct, typedef, union, array of structures, and nested structures.', icon='fas fa-cubes', tags='Structs, Unions, Typedef'),
                TeachingSubject(title='Files', category='C Programming', description='File handling in C: opening, reading, writing, binary I/O, EOF checks, and file pointers.', icon='fas fa-file-code', tags='I/O, Streams, Files'),
                TeachingSubject(title='SQL', category='RDBMS', description='Structured Query Language mastery: DDL, DML, DCL, complex queries, subqueries, and views.', icon='fas fa-database', tags='DDL, DML, Select, Queries'),
                TeachingSubject(title='Normalization', category='RDBMS', description='Eliminating data redundancy: 1NF, 2NF, 3NF, BCNF principles, functional dependencies, and decomposition.', icon='fas fa-sliders-h', tags='1NF, 2NF, 3NF, BCNF'),
                TeachingSubject(title='ER Diagram', category='RDBMS', description='Entity-Relationship modeling: Entities, Attributes, Relationships, Cardinality, and ER-to-Relational conversion.', icon='fas fa-project-diagram', tags='Entities, Relations, Schemas'),
                TeachingSubject(title='Joins', category='RDBMS', description='Combining relational tables: Inner Join, Left Outer Join, Right Outer Join, Full Join, and Cross Join techniques.', icon='fas fa-object-group', tags='Inner, Outer, Cross Joins'),
                TeachingSubject(title='PL/SQL Basics', category='RDBMS', description='Procedural language extension: Anonymous blocks, exception handling, cursors, triggers, and stored procedures.', icon='fas fa-terminal', tags='Blocks, Triggers, Cursors'),
                TeachingSubject(title='Database Design', category='RDBMS', description='End-to-end relational schema architecture, primary/foreign keys, index optimization, and transaction safety (ACID).', icon='fas fa-sitemap', tags='ACID, Keys, Architecture')
            ]
            db.session.add_all(topics)

        # Seed Projects
        if Project.query.count() == 0:
            print("Seeding Projects...")
            projects = [
                Project(
                    title='Polytechnic Student Management System',
                    category='Database',
                    description='A comprehensive relational database system designed in Oracle SQL for managing student attendance, internal marks, and department records.',
                    tech_stack='Oracle SQL, PL/SQL, C Engine',
                    image_url='https://images.unsplash.com/photo-1544383835-bda2bc66a55d?auto=format&fit=crop&w=800&q=80',
                    demo_url='#',
                    github_url='#'
                ),
                Project(
                    title='Interactive C Code Execution Bench',
                    category='C Language',
                    description='A lightweight teaching tool built to demonstrate memory allocation, stack execution, and pointer visualization for polytechnic lab students.',
                    tech_stack='C Language, GCC Compiler, Shell API',
                    image_url='https://images.unsplash.com/photo-1555066931-4365d14bab8c?auto=format&fit=crop&w=800&q=80',
                    demo_url='#',
                    github_url='#'
                ),
                Project(
                    title='Relational Schema Normalizer Tool',
                    category='Database',
                    description='An educational utility application that checks functional dependencies and assists students in decomposing tables up to 3NF.',
                    tech_stack='Python, SQLite, SQL',
                    image_url='https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=800&q=80',
                    demo_url='#',
                    github_url='#'
                )
            ]
            db.session.add_all(projects)

        # Seed Gallery
        if GalleryItem.query.count() == 0:
            print("Seeding Gallery items...")
            gallery = [
                GalleryItem(title='RDBMS Laboratory Session', category='Labs', image_url='https://images.unsplash.com/photo-1531482615713-2afd69097998?auto=format&fit=crop&w=800&q=80', caption='Guiding diploma students through live SQL table creation and join queries.'),
                GalleryItem(title='C Programming Workshop', category='Workshops', image_url='https://images.unsplash.com/photo-1524178232363-1fb2b075b655?auto=format&fit=crop&w=800&q=80', caption='Interactive hands-on session explaining pointer arithmetic and dynamic memory.'),
                GalleryItem(title='SCAD Polytechnic Annual Science & Tech Expo', category='Events', image_url='https://images.unsplash.com/photo-1540575467063-178a50c2df87?auto=format&fit=crop&w=800&q=80', caption='Demonstrating student database mini-projects at SCAD Polytechnic College.'),
                GalleryItem(title='Database Architecture Seminar', category='Classroom', image_url='https://images.unsplash.com/photo-1509062522246-3755977927d7?auto=format&fit=crop&w=800&q=80', caption='Explaining ER Diagram mapping to relational tables on the white board.'),
                GalleryItem(title='Department Technical Symposium', category='Events', image_url='https://images.unsplash.com/photo-1515187029135-18ee286d815b?auto=format&fit=crop&w=800&q=80', caption='Judging competitive coding and database debugging competitions.'),
                GalleryItem(title='Faculty Development Program', category='Workshops', image_url='https://images.unsplash.com/photo-1552664730-d307ca884978?auto=format&fit=crop&w=800&q=80', caption='Attending advanced training on modern cloud databases and PL/SQL optimization.')
            ]
            db.session.add_all(gallery)

        # Seed Certificates
        if Certificate.query.count() == 0:
            print("Seeding Certificates...")
            certs = [
                Certificate(title='Oracle Certified Professional - Database Educator', issuer='Oracle University', issue_date='2021', image_url='https://images.unsplash.com/photo-1589330694653-aded6fac0244?auto=format&fit=crop&w=800&q=80', credential_url='#'),
                Certificate(title='Advanced C Programming & Systems Pedagogy', issuer='Indian Society for Technical Education', issue_date='2020', image_url='https://images.unsplash.com/photo-1434030216411-0b793f4b4173?auto=format&fit=crop&w=800&q=80', credential_url='#'),
                Certificate(title='Excellence in Technical Teaching Award', issuer='SCAD Group of Institutions', issue_date='2022', image_url='https://images.unsplash.com/photo-1567427017947-545c5f8d16ad?auto=format&fit=crop&w=800&q=80', credential_url='#')
            ]
            db.session.add_all(certs)

        # Seed Testimonials
        if Testimonial.query.count() == 0:
            print("Seeding Testimonials...")
            testimonials = [
                Testimonial(
                    name='R. Karthik',
                    role='Diploma Graduate (Computer Engg)',
                    department='SCAD Polytechnic College',
                    content='Our lecturer made C Programming so easy to understand! The breakdown of pointers and array memory structures helped me clear my campus interview easily.',
                    avatar_url='https://images.unsplash.com/photo-1539571696357-5a69c17a67c6?auto=format&fit=crop&w=200&q=80',
                    rating=5
                ),
                Testimonial(
                    name='S. Meena',
                    role='Alumni - Database Administrator',
                    department='Computer Engineering',
                    content='The RDBMS lectures and practical lab sessions on SQL Normalization gave me the exact foundation I needed for my current DBA job.',
                    avatar_url='https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=200&q=80',
                    rating=5
                ),
                Testimonial(
                    name='P. Anand',
                    role='Final Year Student',
                    department='SCAD Polytechnic College',
                    content='Best faculty for programming subjects! Always patient in clarifying doubts in C functions and database queries.',
                    avatar_url='https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=200&q=80',
                    rating=5
                )
            ]
            db.session.add_all(testimonials)

        # Seed Testimonials
        if Testimonial.query.count() == 0:
            print("Seeding Testimonials...")
            testimonials = [
                Testimonial(
                    name='R. Karthik',
                    role='Diploma Graduate (Computer Engg)',
                    department='SCAD Polytechnic College',
                    content='Our lecturer made C Programming so easy to understand! The breakdown of pointers and array memory structures helped me clear my campus interview easily.',
                    rating=5
                ),
                Testimonial(
                    name='S. Meena',
                    role='Alumni - Database Administrator',
                    department='Computer Engineering',
                    content='The RDBMS lectures and practical lab sessions on SQL Normalization gave me the exact foundation I needed for my current DBA job.',
                    rating=5
                ),
                Testimonial(
                    name='P. Anand',
                    role='Final Year Student',
                    department='SCAD Polytechnic College',
                    content='Best faculty for programming subjects! Always patient in clarifying doubts in C functions and database queries.',
                    rating=5
                )
            ]
            db.session.add_all(testimonials)

        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_database()
