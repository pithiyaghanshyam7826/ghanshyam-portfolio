from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# ====== PROFILE (from resume) ======
profile = {
    "name": "Ghanshyam Pithiya",
    "headline": "Python Developer | BCA Graduate | Django · Flask · MySQL",
    "location": "Akhodar, Keshod, Junagadh, Gujarat, India",
    "about": (
        "Enthusiastic and motivated BCA graduate with a solid foundation in programming "
        "and software development. Proficient in Python with practical experience in "
        "application development, data processing, and automation. Passionate about "
        "problem-solving and creating efficient, reliable solutions as an entry-level "
        "Python developer."
    ),
}

# ====== EXPERIENCE / EDUCATION (from resume) ======
experiences = [
    {
        "title": "BCA (Bachelor of Computer Application)",
        "company": "Bhakta Kavi Narsinh Mehta University",
        "period": "2021 – 2024",
        "location": "Gujarat, India",
        "description": (
            "Completed BCA with a cumulative GPA of 3.36, building a strong base in "
            "programming, software development and computer science fundamentals."
        ),
    },
    {
        "title": "HSC (12th Grade)",
        "company": "Shree Aditya Higher School",
        "period": "2020 – 2021",
        "location": "Gujarat, India",
        "description": (
            "Completed Higher Secondary education with 75% and developed analytical "
            "and problem-solving abilities."
        ),
    },
    {
        "title": "SSC (10th Grade)",
        "company": "Shree Prasad Vidya Sankul",
        "period": "2018 – 2019",
        "location": "Gujarat, India",
        "description": (
            "Completed Secondary education with 70%, building a strong academic foundation."
        ),
    },
]

# ====== SKILLS (from Technical + Soft skills) ======
skills = [
    {
        "name": "Python (Core & Advanced)",
        "level": 88,
        "summary": (
            "Proficient in Python with experience in application development, "
            "data processing and automation scripts."
        ),
        "tags": ["Python", "Scripting", "Automation"],
    },
    {
        "name": "Django & Flask",
        "level": 82,
        "summary": (
            "Experience with Python web frameworks for building backend logic, "
            "APIs and simple web applications."
        ),
        "tags": ["Django", "Flask", "Web Apps"],
    },
    {
        "name": "GUI & Desktop Apps (Tkinter)",
        "level": 78,
        "summary": (
            "Developing desktop applications with intuitive interfaces using Tkinter."
        ),
        "tags": ["Tkinter", "Desktop UI"],
    },
    {
        "name": "Databases (MySQL & SQLite)",
        "level": 82,
        "summary": (
            "Designing schemas, writing queries and integrating databases with "
            "Python applications."
        ),
        "tags": ["MySQL", "SQLite", "SQL"],
    },
    {
        "name": "Web Development (HTML, CSS, JS)",
        "level": 80,
        "summary": (
            "Building responsive front-end structures for web apps using HTML, CSS "
            "and basic JavaScript."
        ),
        "tags": ["HTML", "CSS", "JavaScript"],
    },
    {
        "name": "Software Concepts (OOP, DSA)",
        "level": 78,
        "summary": (
            "Understanding of object-oriented programming, data structures and "
            "algorithms applied in Python projects."
        ),
        "tags": ["OOP", "Data Structures", "Algorithms"],
    },
    {
        "name": "Tools & Collaboration",
        "level": 76,
        "summary": (
            "Working with VS Code, PyCharm, Jupyter, Android Studio, Git and GitHub "
            "for development and version control."
        ),
        "tags": ["VS Code", "Git", "GitHub"],
    },
    {
        "name": "Soft Skills",
        "level": 84,
        "summary": (
            "Strong problem-solving, analytical thinking, attention to detail and "
            "effective communication."
        ),
        "tags": ["Problem-Solving", "Communication", "Teamwork"],
    },
]

# ====== PROJECTS (from resume) ======
projects = [
    {
        "badge": "Python · Desktop App",
        "title": "Library Management System",
        "description": (
            "Designed and developed a feature-rich Library Management System using Python. "
            "Implemented modules for book inventory management, member registration, "
            "book issue/return tracking and fine calculation, with file handling and "
            "database connectivity for persistent storage."
        ),
        "points": [
            "Built complete CRUD flow for books and members.",
            "Integrated file handling / database connectivity for data storage.",
            "Created a user-friendly interface to optimise usability and performance.",
        ],
    },
    {
        "badge": "Practice · Learning",
        "title": "Python Practice Scripts & Mini Utilities",
        "description": (
            "Collection of small Python scripts and mini-projects created during learning "
            "to explore automation, data processing and problem-solving patterns."
        ),
        "points": [
            "Focused on clean, readable and modular code.",
            "Practised applying OOP and basic algorithms.",
            "Strengthened debugging and logical thinking.",
        ],
    },
]

# ====== TIMELINE (education & growth) ======
timeline = [
    {
        "year": "2024",
        "title": "Completed BCA (Bachelor of Computer Application)",
        "detail": "Graduated from Bhakta Kavi Narsinh Mehta University with a GPA of 3.36.",
    },
    {
        "year": "2021",
        "title": "Completed HSC (12th)",
        "detail": "Finished Higher Secondary with 75% at Shree Aditya Higher School.",
    },
    {
        "year": "2019",
        "title": "Completed SSC (10th)",
        "detail": "Completed Secondary School with 70% at Shree Prasad Vidya Sankul.",
    },
]

# ====== CONTACT / SOCIALS ======
socials = {
    "email": "shyamahir7826@gmail.com",
    "phone": "+91 63539 32972",
    "linkedin": "https://www.linkedin.com/in/ghanshyam-pithiya-7561252b7",
    # Update this once you have a GitHub:
    "github": "https://github.com/your-github-username",
}


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=profile,
        experiences=experiences,
        skills=skills,
        projects=projects,
        timeline=timeline,
        socials=socials,
        current_year=datetime.now().year,
    )


if __name__ == "__main__":
    app.run(debug=True)
