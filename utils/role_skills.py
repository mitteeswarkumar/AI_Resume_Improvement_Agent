"""
role_skills.py

This file stores a simple predefined dictionary of skills required
for each beginner-level target job role.

We use a fixed dictionary (instead of asking the AI) so that the
skill comparison is reliable, consistent, and always accurate.
"""

# Dictionary mapping each role to its list of important skills.
# Feel free to add more skills or roles later.
ROLE_SKILLS = {
    "Software Developer": [
        "Java", "Python", "C++", "Data Structures", "Algorithms",
        "Git", "GitHub", "SQL", "OOP", "Problem Solving"
    ],
    "Java Developer": [
        "Java", "Spring Boot", "SQL", "MySQL", "Git", "GitHub",
        "REST APIs", "Maven", "Hibernate", "OOP"
    ],
    "Python Developer": [
        "Python", "Django", "Flask", "SQL", "Git", "GitHub",
        "REST APIs", "OOP", "Data Structures", "Pandas"
    ],
    "Frontend Developer": [
        "HTML", "CSS", "JavaScript", "React", "Git", "GitHub",
        "Responsive Design", "Bootstrap", "TypeScript", "UI/UX Basics"
    ],
    "Backend Developer": [
        "Python", "Java", "Node.js", "SQL", "REST APIs", "Git",
        "GitHub", "Database Design", "Authentication", "API Development"
    ],
    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript", "React", "Node.js", "SQL",
        "Git", "GitHub", "REST APIs", "MongoDB"
    ],
    "Data Analyst": [
        "Excel", "SQL", "Python", "Pandas", "Data Visualization",
        "Power BI", "Tableau", "Statistics", "NumPy", "Git"
    ],
    "Data Scientist": [
        "Python", "Pandas", "NumPy", "Machine Learning", "Statistics",
        "SQL", "Data Visualization", "Scikit-learn", "Git", "Jupyter Notebook"
    ],
    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Scikit-learn", "TensorFlow",
        "Pandas", "NumPy", "SQL", "Git", "Statistics", "Model Deployment"
    ],
    "AI Engineer": [
        "Python", "Machine Learning", "Deep Learning", "TensorFlow",
        "PyTorch", "NLP", "Git", "SQL", "APIs", "Model Deployment"
    ],
}


def get_all_roles():
    """Return a list of all available target roles."""
    return list(ROLE_SKILLS.keys())


def get_required_skills(role):
    """Return the list of required skills for a given role.

    If the role does not exist in the dictionary, return an empty list.
    """
    return ROLE_SKILLS.get(role, [])
