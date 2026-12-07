
from flask import Flask, render_template

app = Flask(__name__)

# Profile image path
PROFILE_IMAGE = "images/your-photo.jpg"

# Skills
skills = [
    ("Python", "fa-brands fa-python", "Programming"),
    ("Java", "fa-brands fa-java", "Programming"),
    ("C++", "fa-solid fa-code", "Programming"),
    ("HTML5", "fa-brands fa-html5", "Frontend"),
    ("CSS3", "fa-brands fa-css3-alt", "Frontend"),
    ("JavaScript", "fa-brands fa-js", "Frontend"),
    ("React.js", "fa-brands fa-react", "Frontend"),
    ("Node.js", "fa-brands fa-node-js", "Backend"),
    ("MySQL", "fa-solid fa-database", "Database"),
    ("MongoDB", "fa-solid fa-leaf", "Database"),
    ("Power BI", "fa-solid fa-chart-column", "Analytics"),
    ("Machine Learning", "fa-solid fa-brain", "AI"),
    ("Android Studio", "fa-brands fa-android", "Mobile")
]

# Projects
projects = [
    {
        "name": "Plant Disease Detection",
        "category": "Machine Learning",
        "description": "An ML-based project that identifies plant diseases using leaf images.",
        "image": "images/projects/plant-disease.png",
        "technologies": ["Python", "Machine Learning"]
    },
    {
        "name": "Real-Time Object Detection",
        "category": "Computer Vision",
        "description": "A system that detects objects in real time using computer vision.",
        "image": "images/projects/object-detection.png",
        "technologies": ["Python", "OpenCV"]
    },
    {
        "name": "Online Voting System",
        "category": "Web Development",
        "description": "A user-friendly voting application with database-backed record management.",
        "image": "images/projects/voting.png",
        "technologies": ["HTML", "CSS", "JavaScript", "SQL"]
    },
    {
        "name": "ATM Simulation",
        "category": "Programming",
        "description": "An ATM simulation covering basic banking operations.",
        "image": "images/projects/atm.png",
        "technologies": ["Python", "OOP"]
    },
    {
        "name": "SHOPORA E-Commerce",
        "category": "Full Stack Development",
        "description": "An e-commerce website for browsing products and placing orders.",
        "image": "images/projects/shopora.png",
        "technologies": ["HTML", "CSS", "JavaScript", "Python"]
    }
]

# Certifications
certifications = [
    ("IBM", "Data Analytics Essentials",
     "images/certificates/ibm-analytics.jpg"),
    ("IBM", "Data Analysis with Python",
     "images/certificates/ibm-python.jpg"),
    ("IBM", "Data Visualization Using Python",
     "images/certificates/ibm-visualization.jpg"),
    ("IBM", "Databases and SQL for Data Science",
     "images/certificates/ibm-sql.jpg"),
    ("Workshop", "AI Tools Workshop",
     "images/certificates/ai-workshop.jpg"),
    ("Certification", "Python Certification",
     "images/certificates/python.jpg"),
    ("Certification", "MySQL Certification",
     "images/certificates/mysql.jpg")
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile_image=PROFILE_IMAGE,
        skills=skills,
        projects=projects,
        certifications=certifications
    )


if __name__ == "__main__":
    app.run(debug=True)
