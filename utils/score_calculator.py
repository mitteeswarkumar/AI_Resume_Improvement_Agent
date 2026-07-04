"""
score_calculator.py

This file calculates the overall resume score using simple,
transparent Python logic (NOT the AI model).

Total score = 100 points, broken down as:
    Contact Information        -> 10 points
    Summary/Objective          -> 10 points
    Education                  -> 15 points
    Skills                     -> 15 points
    Projects                   -> 20 points
    Experience/Internships     -> 15 points
    Certifications/Achievements-> 10 points
    Professional Links         -> 5 points
"""


def calculate_resume_score(resume_data):
    """
    Calculate the resume score based on the structured data
    returned by the Resume Agent.

    Parameters:
        resume_data (dict): Structured output from the Resume Agent.

    Returns:
        dict with:
            "total_score": int (0-100)
            "breakdown": dict showing points earned per section
    """

    breakdown = {}

    contact_info = resume_data.get("contact_info", {})
    sections_found = resume_data.get("sections_found", [])

    # --- 1. Contact Information (10 points) ---
    # Full points if at least email AND phone are present
    contact_points = 0
    if contact_info.get("email"):
        contact_points += 5
    if contact_info.get("phone"):
        contact_points += 5
    breakdown["Contact Information"] = contact_points

    # --- 2. Summary/Objective (10 points) ---
    has_summary = _section_present(sections_found, ["Summary", "Objective", "Professional Summary"])
    breakdown["Summary/Objective"] = 10 if has_summary else 0

    # --- 3. Education (15 points) ---
    has_education = _section_present(sections_found, ["Education"])
    breakdown["Education"] = 15 if has_education else 0

    # --- 4. Skills (15 points) ---
    skills = resume_data.get("skills", [])
    if len(skills) >= 5:
        skills_points = 15
    elif len(skills) >= 1:
        skills_points = 8
    else:
        skills_points = 0
    breakdown["Skills"] = skills_points

    # --- 5. Projects (20 points) ---
    projects = resume_data.get("projects", [])
    if len(projects) >= 2:
        projects_points = 20
    elif len(projects) == 1:
        projects_points = 12
    else:
        projects_points = 0
    breakdown["Projects"] = projects_points

    # --- 6. Experience/Internships (15 points) ---
    has_experience = _section_present(sections_found, ["Internship", "Internships", "Experience", "Work Experience"])
    breakdown["Experience/Internships"] = 15 if has_experience else 0

    # --- 7. Certifications/Achievements (10 points) ---
    has_cert_or_achievement = _section_present(
        sections_found, ["Certifications", "Achievements", "Certification", "Achievement"]
    )
    breakdown["Certifications/Achievements"] = 10 if has_cert_or_achievement else 0

    # --- 8. Professional Links (5 points) ---
    links_points = 0
    if contact_info.get("linkedin"):
        links_points += 2.5
    if contact_info.get("github"):
        links_points += 2.5
    breakdown["Professional Links"] = round(links_points, 1)

    # Add up the total score
    total_score = round(sum(breakdown.values()))

    return {
        "total_score": total_score,
        "breakdown": breakdown
    }


def _section_present(sections_found, possible_names):
    """
    Helper function to check if any of the possible section names
    exist in the sections_found list (case-insensitive check).
    """
    sections_found_lower = [s.lower() for s in sections_found]
    for name in possible_names:
        if name.lower() in sections_found_lower:
            return True
    return False
