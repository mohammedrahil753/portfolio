import os
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import DatabaseError
from frontend.models import ContactMessage, Skill, Experience, Project, Education, Certification, Award
from backend.models import Profile
from frontend.utils import prepopulate_defaults

# Helper function for dynamic database schema recovery
def ensure_profile_schema():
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
    except Exception:
        pass

# Call schema check at startup
ensure_profile_schema()

# ───────── Authentication Views ─────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def register_view(request):
    # Handle DB Reset command
    if request.GET.get('reset') == '1':
        try:
            # Delete all entries from all tables
            User.objects.all().delete()
            ContactMessage.objects.all().delete()
            Skill.objects.all().delete()
            Experience.objects.all().delete()
            Project.objects.all().delete()
            Education.objects.all().delete()
            Certification.objects.all().delete()
            Award.objects.all().delete()
            Profile.objects.all().delete()
            
            # Remove resume PDF file if exists
            resume_path = os.path.join(settings.MEDIA_ROOT, 'resume.pdf')
            if os.path.exists(resume_path):
                try:
                    os.remove(resume_path)
                except Exception:
                    pass
            messages.success(request, "Database reset successfully. All dynamic tables have been cleared.")
        except DatabaseError:
            messages.error(request, "Failed to clear dynamic database tables.")
        return redirect('register')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        if username and email and password:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists.")
            else:
                try:
                    user = User.objects.create_user(username=username, email=email, password=password)
                    user.first_name = username.capitalize()
                    user.save()
                    Profile.objects.get_or_create(user=user, email=email)
                    messages.success(request, "Administrator account created successfully. Please login.")
                    return redirect('login')
                except DatabaseError:
                    messages.error(request, "Failed to register new administrator.")
        else:
            messages.error(request, "All fields are required.")
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    messages.success(request, "Successfully logged out.")
    return redirect('login')

# ───────── Dashboard Views ─────────

@login_required(login_url='login')
def dashboard_view(request):
    return render(request, 'dashboard.html', {
        'active_page': 'dashboard',
        'page_title': 'Dashboard'
    })

@login_required(login_url='login')
def about_view(request):
    ensure_profile_schema()
    profile, _ = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'save_bio':
            bio = request.POST.get('bio', '').strip()
            title = request.POST.get('title', '').strip()
            phone_number = request.POST.get('phone_number', '').strip()
            email = request.POST.get('email', '').strip()
            location = request.POST.get('location', '').strip()
            linkedin_url = request.POST.get('linkedin_url', '').strip()
            github_url = request.POST.get('github_url', '').strip()
            whatsapp_url = request.POST.get('whatsapp_url', '').strip()
            instagram_url = request.POST.get('instagram_url', '').strip()
            facebook_url = request.POST.get('facebook_url', '').strip()
            try:
                profile.bio = bio if bio else None
                profile.title = title if title else None
                profile.phone_number = phone_number if phone_number else None
                profile.email = email if email else None
                profile.location = location if location else None
                profile.linkedin_url = linkedin_url if linkedin_url else None
                profile.github_url = github_url if github_url else None
                profile.whatsapp_url = whatsapp_url if whatsapp_url else None
                profile.instagram_url = instagram_url if instagram_url else None
                profile.facebook_url = facebook_url if facebook_url else None
                profile.save()
                messages.success(request, "Profile settings saved successfully.")
            except DatabaseError:
                messages.error(request, "Failed to save profile settings.")
        elif action == 'delete_bio':
            try:
                profile.bio = None
                profile.save()
                messages.success(request, "Professional Summary deleted successfully.")
            except DatabaseError:
                messages.error(request, "Failed to delete Professional Summary.")
        return redirect('about')
        
    return render(request, 'about.html', {
        'active_page': 'about',
        'page_title': 'About',
        'profile': profile
    })

@login_required(login_url='login')
def skills_view(request):
    try:
        prepopulate_defaults()
    except Exception:
        pass
        
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            name = request.POST.get('name', '').strip()
            category = request.POST.get('category', '').strip()
            if name and category:
                try:
                    Skill.objects.create(name=name, category=category)
                    messages.success(request, "Skill added successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to save skill.")
            else:
                messages.error(request, "Skill Name and Category are required.")
        elif action == 'edit':
            skill_id = request.POST.get('skill_id')
            name = request.POST.get('name', '').strip()
            category = request.POST.get('category', '').strip()
            if skill_id and name and category:
                try:
                    Skill.objects.filter(id=skill_id).update(name=name, category=category)
                    messages.success(request, "Skill updated successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to update skill.")
            else:
                messages.error(request, "Skill Name, Category, and Skill ID are required.")
        elif action == 'delete':
            skill_id = request.POST.get('skill_id')
            if skill_id:
                try:
                    Skill.objects.filter(id=skill_id).delete()
                    messages.success(request, "Skill deleted successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to delete skill.")
        return redirect('skills')
        
    skills = Skill.objects.all()
    return render(request, 'skills.html', {
        'active_page': 'skills',
        'page_title': 'Skills',
        'skills': skills
    })

@login_required(login_url='login')
def experience_view(request):
    try:
        prepopulate_defaults()
    except Exception:
        pass
        
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            role = request.POST.get('role', '').strip()
            company = request.POST.get('company', '').strip()
            location = request.POST.get('location', '').strip()
            duration = request.POST.get('duration', '').strip()
            description = request.POST.get('description', '').strip()
            if role and company and duration:
                try:
                    Experience.objects.create(
                        role=role, company=company, location=location,
                        duration=duration, description=description
                    )
                    messages.success(request, "Experience entry added successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to save experience entry.")
            else:
                messages.error(request, "Role, Company, and Duration are required.")
        elif action == 'edit':
            exp_id = request.POST.get('exp_id')
            role = request.POST.get('role', '').strip()
            company = request.POST.get('company', '').strip()
            location = request.POST.get('location', '').strip()
            duration = request.POST.get('duration', '').strip()
            description = request.POST.get('description', '').strip()
            if exp_id and role and company and duration:
                try:
                    Experience.objects.filter(id=exp_id).update(
                        role=role, company=company, location=location,
                        duration=duration, description=description
                    )
                    messages.success(request, "Experience entry updated successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to update experience entry.")
            else:
                messages.error(request, "Role, Company, Duration, and Experience ID are required.")
        elif action == 'delete':
            exp_id = request.POST.get('exp_id')
            if exp_id:
                try:
                    Experience.objects.filter(id=exp_id).delete()
                    messages.success(request, "Experience entry deleted successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to delete experience entry.")
        return redirect('experience')
        
    experiences = Experience.objects.all().order_by('-id')
    return render(request, 'experince.html', {
        'active_page': 'experience',
        'page_title': 'Experience',
        'experiences': experiences
    })

@login_required(login_url='login')
def projects_view(request):
    try:
        prepopulate_defaults()
    except Exception:
        pass
        
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'add':
            title = request.POST.get('title', '').strip()
            badge = request.POST.get('badge', '').strip()
            tech_stack = request.POST.get('tech_stack', '').strip()
            description = request.POST.get('description', '').strip()
            highlights = request.POST.get('highlights', '').strip()
            github_link = request.POST.get('github_link', '').strip()
            live_link = request.POST.get('live_link', '').strip()
            if title and badge and tech_stack and description:
                try:
                    Project.objects.create(
                        title=title, badge=badge, tech_stack=tech_stack,
                        description=description, highlights=highlights,
                        github_link=github_link if github_link else None,
                        live_link=live_link if live_link else None
                    )
                    messages.success(request, "Project added successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to save project.")
            else:
                messages.error(request, "Title, Badge, Tech Stack, and Description are required.")
        elif action == 'edit':
            project_id = request.POST.get('project_id')
            title = request.POST.get('title', '').strip()
            badge = request.POST.get('badge', '').strip()
            tech_stack = request.POST.get('tech_stack', '').strip()
            description = request.POST.get('description', '').strip()
            highlights = request.POST.get('highlights', '').strip()
            github_link = request.POST.get('github_link', '').strip()
            live_link = request.POST.get('live_link', '').strip()
            if project_id and title and badge and tech_stack and description:
                try:
                    Project.objects.filter(id=project_id).update(
                        title=title, badge=badge, tech_stack=tech_stack,
                        description=description, highlights=highlights,
                        github_link=github_link if github_link else None,
                        live_link=live_link if live_link else None
                    )
                    messages.success(request, "Project updated successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to update project.")
            else:
                messages.error(request, "Title, Badge, Tech Stack, Description, and Project ID are required.")
        elif action == 'delete':
            project_id = request.POST.get('project_id')
            if project_id:
                try:
                    Project.objects.filter(id=project_id).delete()
                    messages.success(request, "Project deleted successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to delete project.")
        return redirect('projects')
        
    projects = Project.objects.all().order_by('-id')
    return render(request, 'projects.html', {
        'active_page': 'projects',
        'page_title': 'Projects',
        'projects': projects
    })

@login_required(login_url='login')
def education_view(request):
    try:
        prepopulate_defaults()
    except Exception:
        pass
        
    if request.method == 'POST':
        action = request.POST.get('action')
        try:
            if action == 'add_education':
                degree = request.POST.get('degree', '').strip()
                institution = request.POST.get('institution', '').strip()
                location = request.POST.get('location', '').strip()
                duration = request.POST.get('duration', '').strip()
                details = request.POST.get('details', '').strip()
                if degree and institution and duration:
                    Education.objects.create(
                        degree=degree, institution=institution, location=location,
                        duration=duration, details=details
                    )
                    messages.success(request, "Education entry added successfully.")
                else:
                    messages.error(request, "Degree, Institution, and Duration are required.")
            elif action == 'edit_education':
                edu_id = request.POST.get('edu_id')
                degree = request.POST.get('degree', '').strip()
                institution = request.POST.get('institution', '').strip()
                location = request.POST.get('location', '').strip()
                duration = request.POST.get('duration', '').strip()
                details = request.POST.get('details', '').strip()
                if edu_id and degree and institution and duration:
                    Education.objects.filter(id=edu_id).update(
                        degree=degree, institution=institution, location=location,
                        duration=duration, details=details
                    )
                    messages.success(request, "Education entry updated successfully.")
                else:
                    messages.error(request, "Degree, Institution, Duration, and ID are required.")
            elif action == 'delete_education':
                edu_id = request.POST.get('edu_id')
                if edu_id:
                    Education.objects.filter(id=edu_id).delete()
                    messages.success(request, "Education entry deleted.")
            elif action == 'add_certification':
                title = request.POST.get('title', '').strip()
                authority = request.POST.get('authority', '').strip()
                if title and authority:
                    Certification.objects.create(title=title, authority=authority)
                    messages.success(request, "Certification added successfully.")
                else:
                    messages.error(request, "Title and Authority are required.")
            elif action == 'edit_certification':
                cert_id = request.POST.get('cert_id')
                title = request.POST.get('title', '').strip()
                authority = request.POST.get('authority', '').strip()
                if cert_id and title and authority:
                    Certification.objects.filter(id=cert_id).update(title=title, authority=authority)
                    messages.success(request, "Certification updated successfully.")
                else:
                    messages.error(request, "Title, Authority, and ID are required.")
            elif action == 'delete_certification':
                cert_id = request.POST.get('cert_id')
                if cert_id:
                    Certification.objects.filter(id=cert_id).delete()
                    messages.success(request, "Certification deleted.")
            elif action == 'add_award':
                title = request.POST.get('title', '').strip()
                subtitle = request.POST.get('subtitle', '').strip()
                description = request.POST.get('description', '').strip()
                if title and subtitle and description:
                    Award.objects.create(title=title, subtitle=subtitle, description=description)
                    messages.success(request, "Award/Achievement added.")
                else:
                    messages.error(request, "Title, Subtitle, and Description are required.")
            elif action == 'edit_award':
                award_id = request.POST.get('award_id')
                title = request.POST.get('title', '').strip()
                subtitle = request.POST.get('subtitle', '').strip()
                description = request.POST.get('description', '').strip()
                if award_id and title and subtitle and description:
                    Award.objects.filter(id=award_id).update(title=title, subtitle=subtitle, description=description)
                    messages.success(request, "Award/Achievement updated.")
                else:
                    messages.error(request, "Title, Subtitle, Description, and ID are required.")
            elif action == 'delete_award':
                award_id = request.POST.get('award_id')
                if award_id:
                    Award.objects.filter(id=award_id).delete()
                    messages.success(request, "Award deleted.")
        except DatabaseError:
            messages.error(request, "Failed to execute database action.")
        return redirect('education')
        
    educations = Education.objects.all().order_by('-id')
    certifications = Certification.objects.all().order_by('-id')
    awards = Award.objects.all().order_by('-id')
    
    return render(request, 'education.html', {
        'active_page': 'education',
        'page_title': 'Education & Awards',
        'educations': educations,
        'certifications': certifications,
        'awards': awards
    })

@login_required(login_url='login')
def resume_view(request):
    resume_path = os.path.join(settings.MEDIA_ROOT, 'resume.pdf')
    
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'upload':
            if 'resume' not in request.FILES:
                messages.error(request, "No file selected.")
            else:
                myfile = request.FILES['resume']
                if not myfile.name.lower().endswith('.pdf'):
                    messages.error(request, "Invalid file format. Only PDF files are allowed.")
                else:
                    try:
                        # Clean old resume if it exists to prevent suffixing
                        if os.path.exists(resume_path):
                            os.remove(resume_path)
                            
                        # Ensure media folder exists
                        os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
                        
                        # Save file directly as resume.pdf
                        with open(resume_path, 'wb+') as destination:
                            for chunk in myfile.chunks():
                                destination.write(chunk)
                        messages.success(request, "Resume PDF uploaded successfully.")
                    except Exception:
                        messages.error(request, "Failed to save uploaded resume file.")
        elif action == 'delete':
            if os.path.exists(resume_path):
                try:
                    os.remove(resume_path)
                    messages.success(request, "Resume PDF deleted successfully.")
                except Exception:
                    messages.error(request, "Failed to delete resume file.")
            else:
                messages.warning(request, "No resume PDF file found to delete.")
        return redirect('resume')
        
    has_resume = os.path.exists(resume_path)
    resume_size_kb = 0
    if has_resume:
        try:
            resume_size_kb = round(os.path.getsize(resume_path) / 1024.0, 1)
        except Exception:
            pass
            
    return render(request, 'resume.html', {
        'active_page': 'resume',
        'page_title': 'Resume',
        'has_resume': has_resume,
        'resume_size_kb': resume_size_kb,
        'resume_url': settings.MEDIA_URL + 'resume.pdf'
    })

@login_required(login_url='login')
def contactsletstalk_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'delete':
            message_id = request.POST.get('message_id')
            if message_id:
                try:
                    ContactMessage.objects.filter(id=message_id).delete()
                    messages.success(request, "Contact message deleted successfully.")
                except DatabaseError:
                    messages.error(request, "Failed to delete contact message.")
        return redirect('contactsletstalk')
        
    messages_list = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'contactletstalk.html', {
        'active_page': 'messages',
        'page_title': 'Contact Messages',
        'messages_list': messages_list
    })
