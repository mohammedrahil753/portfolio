from frontend.models import Skill, Experience, Project, Education, Certification, Award

def prepopulate_defaults():
    # 1. Skills
    if Skill.objects.count() == 0:
        default_skills = [
            ('Python', 'Languages'),
            ('Django', 'Backend'),
            ('Django REST Framework', 'Backend'),
            ('HTML5', 'Frontend'),
            ('CSS3', 'Frontend'),
            ('JavaScript', 'Frontend'),
            ('Bootstrap', 'Frontend'),
            ('MySQL', 'Databases'),
            ('SQLite', 'Databases'),
            ('Git', 'Tools'),
            ('GitHub', 'Tools'),
            ('VS Code', 'Tools'),
            ('PyCharm', 'Tools'),
            ('Postman', 'Tools'),
            ('Claude', 'Tools'),
            ('GitHub Copilot', 'Tools'),
            ('Antigravity', 'Tools'),
            ('PythonAnywhere', 'Deployment'),
            ('MVT Architecture', 'Concepts'),
            ('REST APIs', 'Concepts'),
            ('CRUD Operations', 'Concepts'),
            ('ORM', 'Concepts'),
            ('Authentication & Authorization', 'Concepts'),
            ('API Testing', 'Concepts'),
            ('Version Control', 'Concepts'),
            ('Responsive Web Design', 'Concepts'),
        ]
        for name, category in default_skills:
            try:
                Skill.objects.get_or_create(name=name, category=category)
            except Exception:
                pass

    # 2. Experience
    if Experience.objects.count() == 0:
        try:
            Experience.objects.create(
                role="Python Full Stack Developer Intern",
                company="Zoople Technologies",
                location="Calicut, Kerala",
                duration="Dec 2024 - May 2025",
                description=(
                    "Engineered and deployed 3 full-stack web applications using Python, Django, HTML, CSS, "
                    "JavaScript, and Bootstrap as part of an intensive full-stack training program.\n"
                    "Architected relational database schemas in MySQL and SQLite across 3 production-style applications.\n"
                    "Built RESTful CRUD functionality, secure user authentication, and role-based access "
                    "control supporting up to 3 user roles per application.\n"
                    "Collaborated with mentors and peers in an agile-style development environment, using Git "
                    "for version control while debugging and refining features across 3 applications to "
                    "improve reliability.\n"
                    "Translated business requirements into front-end and back-end components for 3 end-to-end "
                    "projects, strengthening exposure to the complete SDLC."
                )
            )
        except Exception:
            pass

    # 3. Project
    if Project.objects.count() == 0:
        default_projects = [
            {
                "title": "Easy Tickets — Travel Booking Platform",
                "badge": "Web Application",
                "tech_stack": "Django, Python, HTML, CSS, JavaScript, Bootstrap, SQLite",
                "description": "Developed a full-stack travel booking platform supporting end-to-end ticket search, booking, and management for 2 user roles (customer and admin).",
                "highlights": (
                    "Developed a full-stack travel booking platform supporting end-to-end ticket search, booking, and management for 2 user roles (customer and admin).\n"
                    "Structured a relational database schema in SQLite spanning 3 core entities — users, bookings, and travel listings — for efficient data handling."
                )
            },
            {
                "title": "Medi-Plus — Hospital Management & Appointment Booking System",
                "badge": "Web Application",
                "tech_stack": "Django, Python, HTML, CSS, JavaScript, SQLite",
                "description": "Built a hospital management system enabling patients to browse doctor profiles and book appointments online.",
                "highlights": (
                    "Built a hospital management system enabling patients to browse doctor profiles and book appointments online.\n"
                    "Implemented session-based authentication and role-based access control across 3 user roles — patient, doctor, and admin.\n"
                    "Streamlined CRUD functionality for doctor and appointment management, improving administrative efficiency."
                )
            },
            {
                "title": "Personal Portfolio Website",
                "badge": "Personal Portfolio",
                "tech_stack": "Django, HTML, CSS, JavaScript, Bootstrap, SQLite",
                "description": "Designed a fully responsive personal portfolio site to showcase projects, skills, and certifications.",
                "highlights": (
                    "Designed a fully responsive personal portfolio site to showcase projects, skills, and certifications.\n"
                    "Integrated a functional contact form with Django backend handling for direct visitor inquiries."
                )
            },
            {
                "title": "Brain Wave Wheelchair — BCI-Based Assistive Device",
                "badge": "IoT / Hardware",
                "tech_stack": "Embedded Systems / IoT",
                "description": "Engineered a BCI-controlled smart wheelchair integrating 2 health sensors (pulse oximeter, accelerometer) with obstacle detection and caregiver data sharing.",
                "highlights": "Engineered a BCI-controlled smart wheelchair integrating 2 health sensors (pulse oximeter, accelerometer) with obstacle detection and caregiver data sharing."
            },
            {
                "title": "Password-Based Circuit Breaker for Lineman Safety",
                "badge": "Hardware Award-Winner",
                "tech_stack": "Arduino / Embedded Systems — 2nd Prize, College Tech Fest",
                "description": "Programmed an Arduino-based circuit breaker combining Bluetooth control with password authentication for dual-layer protection against electrical accidents.",
                "highlights": "Programmed an Arduino-based circuit breaker combining Bluetooth control with password authentication for dual-layer protection against electrical accidents."
            }
        ]
        for proj in default_projects:
            try:
                Project.objects.create(**proj)
            except Exception:
                pass

    # 4. Education
    if Education.objects.count() == 0:
        try:
            Education.objects.create(
                degree="B.Tech, Electronics & Communication Engineering",
                institution="Al Ameen Engineering College",
                location="Palakkad, India",
                duration="Nov 2021 – Jun 2025",
                details="CGPA: 6.43/10"
            )
        except Exception:
            pass

    # 5. Certification
    if Certification.objects.count() == 0:
        default_certs = [
            {"title": "Python Full Stack Development", "authority": "Zoople Technologies"},
            {"title": "AI and Machine Learning Using Python", "authority": "Pantech e-Learning"}
        ]
        for cert in default_certs:
            try:
                Certification.objects.create(**cert)
            except Exception:
                pass

    # 6. Award
    if Award.objects.count() == 0:
        try:
            Award.objects.create(
                title="Password-Based Circuit Breaker for Lineman Safety",
                subtitle="2nd Prize & Academic Excellence — College Tech Fest",
                description="Recognized for academic excellence and secured 2nd Prize at the College Tech Fest, judged among multiple engineering teams for innovation and technical execution."
            )
        except Exception:
            pass
