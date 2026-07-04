"""
feedback_agent.py

This is Agent 3: The Feedback Agent.

Its job is to combine the output of the Resume Agent and the
Skill Agent, and generate simple, beginner-friendly feedback
using the Gemini AI model.

Output format (Python dictionary):
{
    "strengths": [...],
    "weaknesses": [...],
    "missing_sections": [...],
    "suggestions": [...],
    "next_steps": [...]
}
"""

import json
import google.generativeai as genai


def run_feedback_agent(resume_data, skill_data, model_name="gemini-1.5-flash"):
    """
    Generate feedback based on the Resume Agent and Skill Agent outputs.

    Parameters:
        resume_data (dict): Output from the Resume Agent.
        skill_data (dict): Output from the Skill Agent.
        model_name (str): The Gemini model to use.

    Returns:
        dict: Feedback data (see format above).
    """

    prompt = f"""
You are a friendly Resume Feedback Agent helping a 2nd-year engineering
student improve their resume. Use simple, easy-to-understand English.
Avoid complex words.

Here is the structured resume analysis:
{json.dumps(resume_data, indent=2)}

Here is the skill gap analysis for the target role "{skill_data.get('target_role', '')}":
{json.dumps(skill_data, indent=2)}

Based on this information, return ONLY a valid JSON object (no markdown,
no explanation, no ```json fences) in exactly this structure:

{{
  "strengths": ["3 to 5 short points about what is good in the resume"],
  "weaknesses": ["3 to 5 short points about weak sections or content"],
  "missing_sections": ["list of important sections that are missing"],
  "suggestions": ["5 to 8 short, clear, actionable improvement suggestions"],
  "next_steps": ["3 to 4 short priority-ordered next steps for the student to follow"]
}}
"""

    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        cleaned_text = _clean_json_text(raw_text)
        feedback_data = json.loads(cleaned_text)
        return feedback_data

    except Exception as error:
        print(f"Feedback Agent error: {error}")
        return _empty_feedback_data(resume_data, skill_data)


def _clean_json_text(text):
    """Remove markdown code fences if the model accidentally adds them."""
    text = text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
    return text.strip()


def _empty_feedback_data(resume_data, skill_data):
    """Return a safe fallback if the AI call fails, using rule-based logic."""
    missing_sections = resume_data.get("sections_missing", [])
    missing_skills = skill_data.get("missing_skills", [])

    suggestions = ["Add a short professional summary at the top of your resume."]
    if missing_skills:
        top_skill = missing_skills[0]
        suggestions.append(f"Learn and add {top_skill} to strengthen your skill set.")
    suggestions.append("Add measurable results to your project descriptions.")
    suggestions.append("Include links to your GitHub and LinkedIn profiles.")

    return {
        "strengths": ["Resume was uploaded and processed successfully."],
        "weaknesses": ["Could not generate detailed AI feedback. Please try again."],
        "missing_sections": missing_sections,
        "suggestions": suggestions,
        "next_steps": ["Review the missing sections and skills listed above."]
    }
