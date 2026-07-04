"""
skill_agent.py

This is Agent 2: The Skill Agent.

Its job is to compare the skills found by the Resume Agent
with the skills required for the student's target job role.

We use a predefined dictionary (utils/role_skills.py) instead of
asking the AI, so the comparison is reliable and consistent.

Output format (Python dictionary):
{
    "target_role": "...",
    "current_skills": [...],
    "missing_skills": [...],
    "recommended_skills": [...],
    "match_percentage": 0-100
}
"""

from utils.role_skills import get_required_skills


def run_skill_agent(resume_data, target_role):
    """
    Compare the candidate's current skills with the required
    skills for the target role.

    Parameters:
        resume_data (dict): Output from the Resume Agent (must contain "skills").
        target_role (str): The role selected by the user.

    Returns:
        dict: Skill gap analysis (see format above).
    """

    # Get the candidate's current skills from the Resume Agent output.
    current_skills = resume_data.get("skills", [])

    # Get the required skills for the selected role.
    required_skills = get_required_skills(target_role)

    # Do a case-insensitive comparison so "python" and "Python" match.
    current_skills_lower = [skill.lower().strip() for skill in current_skills]

    missing_skills = []
    matched_skills = []

    for required_skill in required_skills:
        if required_skill.lower().strip() in current_skills_lower:
            matched_skills.append(required_skill)
        else:
            missing_skills.append(required_skill)

    # Recommend the top missing skills (max 5) as "next skills to learn".
    recommended_skills = missing_skills[:5]

    # Calculate match percentage (how many required skills the student already has).
    if required_skills:
        match_percentage = round((len(matched_skills) / len(required_skills)) * 100)
    else:
        match_percentage = 0

    return {
        "target_role": target_role,
        "current_skills": current_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "recommended_skills": recommended_skills,
        "match_percentage": match_percentage
    }
