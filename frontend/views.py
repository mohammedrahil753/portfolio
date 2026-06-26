import os
from django.conf import settings
from django.shortcuts import render, redirect
from django.urls import reverse
from django.db import DatabaseError
from frontend.models import ContactMessage, Skill, Experience, Project, Education, Certification, Award
from backend.models import Profile


def home(request):
    success = request.GET.get('success') == '1'
    error = None

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject', 'General Inquiry')
        message = request.POST.get('message')

        if not name or not email or not message:
            error = 'All fields are required.'
        else:
            try:
                # Save the contact message to the database
                ContactMessage.objects.create(
                    name=name,
                    email=email,
                    subject=subject,
                    message=message
                )
                # Redirect to avoid form resubmission and clear inputs
                return redirect(reverse('home') + '?success=1#contact')
            except Exception as e:
                error = 'An error occurred. Please try again.'

    # Retrieve CMS dynamic details from database with pending-migration safety
    try:
        from frontend.utils import prepopulate_defaults
        prepopulate_defaults()
        profile = Profile.objects.first()
        skills = Skill.objects.all()
        experiences = list(Experience.objects.all().order_by('-id'))
        projects = list(Project.objects.all().order_by('-id'))
        education = Education.objects.all().order_by('-id')
        certifications = Certification.objects.all().order_by('-id')
        awards = Award.objects.all().order_by('-id')

        # Split bullet points
        for exp in experiences:
            exp.bullets = [line.strip() for line in exp.description.split('\n') if line.strip()]
        for proj in projects:
            proj.bullets = [line.strip() for line in proj.highlights.split('\n') if line.strip()] if proj.highlights else []

    except DatabaseError:
        import sqlite3
        db_path = os.path.join(settings.BASE_DIR, 'db.sqlite3')
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Create base table with user_id foreign key if it does not exist
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS backend_profile (
                id integer PRIMARY KEY AUTOINCREMENT,
                user_id integer NOT NULL UNIQUE REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED
            );
            """)
            
            # Get existing columns list
            cursor.execute("PRAGMA table_info(backend_profile);")
            existing_cols = [row[1] for row in cursor.fetchall()]
            
            # List of columns to ensure exist
            cols_to_add = {
                'title': 'varchar(150) NULL',
                'bio': 'text NULL',
                'phone_number': 'varchar(50) NULL',
                'email': 'varchar(254) NULL',
                'location': 'varchar(150) NULL',
                'linkedin_url': 'varchar(250) NULL',
                'github_url': 'varchar(250) NULL',
                'whatsapp_url': 'varchar(250) NULL',
                'instagram_url': 'varchar(250) NULL',
                'facebook_url': 'varchar(250) NULL'
            }
            
            # Dynamically add any missing columns
            for col_name, col_type in cols_to_add.items():
                if col_name not in existing_cols:
                    cursor.execute(f"ALTER TABLE backend_profile ADD COLUMN {col_name} {col_type};")
                    
            cursor.execute("SELECT id FROM django_migrations WHERE app = 'backend' AND name = '0001_initial'")
            if not cursor.fetchone():
                cursor.execute("INSERT INTO django_migrations (app, name, applied) VALUES ('backend', '0001_initial', datetime('now'))")
            conn.commit()
            conn.close()

            from frontend.utils import prepopulate_defaults
            prepopulate_defaults()
            profile = Profile.objects.first()
            skills = Skill.objects.all()
            experiences = list(Experience.objects.all().order_by('-id'))
            projects = list(Project.objects.all().order_by('-id'))
            education = Education.objects.all().order_by('-id')
            certifications = Certification.objects.all().order_by('-id')
            awards = Award.objects.all().order_by('-id')

            for exp in experiences:
                exp.bullets = [line.strip() for line in exp.description.split('\n') if line.strip()]
            for proj in projects:
                proj.bullets = [line.strip() for line in proj.highlights.split('\n') if line.strip()] if proj.highlights else []
        except Exception:
            profile = None
            skills = []
            experiences = []
            projects = []
            education = []
            certifications = []
            awards = []

    # Map skills into categories for the skills grid rendering
    skills_by_category = {}
    for skill in skills:
        cat = skill.category
        if cat not in skills_by_category:
            skills_by_category[cat] = []
        skills_by_category[cat].append(skill.name)

    resume_path = os.path.join(settings.MEDIA_ROOT, 'resume.pdf')
    has_resume = os.path.exists(resume_path)

    context = {
        'success': success,
        'error': error,
        'profile': profile,
        'skills_by_category': skills_by_category,
        'experiences': experiences,
        'projects': projects,
        'education': education,
        'certifications': certifications,
        'awards': awards,
        'has_resume': has_resume,
    }

    return render(request, 'home.html', context)


from django.http import FileResponse, Http404

def download_resume(request):
    resume_path = os.path.join(settings.MEDIA_ROOT, 'resume.pdf')
    if os.path.exists(resume_path):
        return FileResponse(open(resume_path, 'rb'), as_attachment=True, filename='Resume.pdf')
    raise Http404("Resume not found")

