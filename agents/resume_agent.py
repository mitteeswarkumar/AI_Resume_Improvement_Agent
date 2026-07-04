"""
resume_agent.py

This is Agent 1: The Resume Agent.

Its job is to read the raw resume text and extract structured
information from it using the Gemini AI model.

Output format (Python dictionary):
{
    "name": "...",
    "contact_info": {
        "email": true/false,
        "phone": true/false,
        "linkedin": true/false,
        "github": true/false
    },
    "sections_found": [...],
    "sections_missing": [...],
    "skills": [...],
    "soft_skills": [...],
    "projects": [...],
    "internships": [...],
    "experience": [...],
    "certifications": [...],
    "achievements": [...],
    "coding_profiles": [...]
}
"""

import json
import google.generativeai as genai


# The list of sections we expect a good resume to have.
ALL_POSSIBLE_SECTIONS = [
    "Summary", "Education", "Skills", "Projects", "Internships",
    "Experience", "Certifications", "Achievements", "Coding Profiles"
]


def run_resume_agent(resume_text, model_name="gemini-1.5-flash"):
    """
    Analyze the resume text and return structured information.

    Parameters:
        resume_text (str): The raw text of the resume.
        model_name (str): The Gemini model to use.

    Returns:
        dict: Structured resume data (see format above).
    """

    # Build a clear prompt asking Gemini to return ONLY JSON.
    prompt = f"""
You are a Resume Analysis Agent. Read the resume text below and extract
structured information from it.

Return ONLY a valid JSON object. Do not add any explanation, comments,
or markdown formatting like ```json. Just the raw JSON object.

The JSON must follow exactly this structure:
{{
  "name": "candidate's full name or empty string if not found",
  "contact_info": {{
    "email": true or false,
    "phone": true or false,
    "linkedin": true or false,
    "github": true or false
  }},
  "sections_found": ["list of sections that are clearly present, choose only from: {ALL_POSSIBLE_SECTIONS}"],
  "sections_missing": ["list of sections that are missing, choose only from: {ALL_POSSIBLE_SECTIONS}"],
  "skills": ["list of technical skills mentioned in the resume"],
  "soft_skills": ["list of soft skills mentioned, like communication, teamwork"],
  "projects": ["short titles of projects mentioned"],
  "internships": ["short titles/companies of internships mentioned"],
  "experience": ["short titles/companies of work experience mentioned"],
  "certifications": ["list of certifications mentioned"],
  "achievements": ["list of achievements/awards mentioned"],
  "coding_profiles": ["list of coding profile platforms mentioned, like LeetCode, HackerRank, Codeforces"]
}}

Resume text:
\"\"\"
{resume_text}
\"\"\"
"""

    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        # Sometimes the model may wrap output in ```json ... ``` even when told not to.
        # We clean that up here just in case.
        cleaned_text = _clean_json_text(raw_text)

        resume_data = json.loads(cleaned_text)
        return resume_data

    except Exception as error:
        print(f"Resume Agent error: {error}")
        # Return a safe empty structure so the app does not crash.
        return _empty_resume_data()


def _clean_json_text(text):
    """Remove markdown code fences if the model accidentally adds them."""
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        # Remove a leading "json" word if present
        if text.lower().startswith("json"):
            text = text[4:]
    return text.strip()


def _empty_resume_data():
    """Return a safe default structure when something goes wrong."""
    return {
        "name": "",
        "contact_info": {
            "email": False,
            "phone": False,
            "linkedin": False,
            "github": False
        },
        "sections_found": [],
        "sections_missing": ALL_POSSIBLE_SECTIONS,
        "skills": [],
        "soft_skills": [],
        "projects": [],
        "internships": [],
        "experience": [],
        "certifications": [],
        "achievements": [],
        "coding_profiles": []
    }
