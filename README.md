# AI Resume Improvement Agent 📄🤖

A simple, beginner-friendly AI Agents project that helps students analyze
and improve their resumes using intelligent, sequential AI agents.

Built for the **Kaggle AI Agents Hackathon**, and designed to be easy to
understand for 2nd-year engineering students.

---

## 📌 Problem Statement

Many students struggle to know:
- Which sections their resume is missing
- Whether their resume matches their target job role
- What specific skills they need to learn next
- How to improve weak or unclear resume content

This project solves that problem using an automated, AI-powered resume
review system.

---

## ✨ Features

- Upload a resume as a **PDF** or **paste resume text** directly
- Automatic extraction of resume sections, skills, and contact details
- Skill gap analysis against 10 beginner-friendly target job roles
- Transparent, rule-based **Resume Score (0–100)**
- Clear strengths, weaknesses, and missing sections
- AI-generated, beginner-friendly improvement suggestions
- A prioritized "Recommended Next Steps" learning plan

---

## 🧠 AI Agent Architecture

This project uses **3 simple AI agents** that work together, one after another:

### 1. Resume Agent
Reads the resume text and extracts structured information:
name, contact info, sections found/missing, skills, projects,
internships, experience, certifications, achievements, coding profiles.

### 2. Skill Agent
Compares the skills extracted by the Resume Agent with the required
skills for the student's selected target role (using a predefined
role-to-skills dictionary), and identifies missing/recommended skills.

### 3. Feedback Agent
Combines the Resume Agent and Skill Agent outputs to generate simple,
actionable feedback: strengths, weaknesses, suggestions, and next steps.

**Important:** The agents run **sequentially** — the output of the Resume
Agent feeds into the Skill Agent, and both outputs feed into the Feedback
Agent. This is what makes it a true AI Agent workflow, not just three
separate API calls.

---

## 🔄 Application Workflow

```
User Uploads Resume
        ↓
PDF Text Extraction
        ↓
Resume Agent
        ↓
Structured Resume Analysis
        ↓
Skill Agent
        ↓
Skill Gap Analysis
        ↓
Feedback Agent
        ↓
Final Resume Improvement Report
```

---

## 🛠️ Technology Stack

| Layer              | Technology              |
|---------------------|--------------------------|
| Frontend            | Streamlit                |
| Backend             | Python                   |
| AI Model            | Google Gemini API        |
| PDF Processing      | pypdf                    |
| Environment Config  | python-dotenv            |
| Data Handling       | pandas (optional)        |

---

## 📁 Folder Structure

```
ai-resume-improvement-agent/
│
├── app.py
├── requirements.txt
├── .env.example
├── README.md
│
├── agents/
│   ├── __init__.py
│   ├── resume_agent.py
│   ├── skill_agent.py
│   └── feedback_agent.py
│
├── utils/
│   ├── __init__.py
│   ├── pdf_reader.py
│   ├── score_calculator.py
│   └── role_skills.py
│
└── data/
    └── sample_resume.txt
```

---

## 🚀 Installation Steps

### 1. Clone or download this project

Make sure you have the full `ai-resume-improvement-agent` folder on your computer.

### 2. Create a virtual environment

**Windows:**
```
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install requirements

```
pip install -r requirements.txt
```

### 4. Create your `.env` file

Copy `.env.example` and rename the copy to `.env`:

**Windows:**
```
copy .env.example .env
```

**Mac/Linux:**
```
cp .env.example .env
```

### 5. Add your Gemini API key

Open the `.env` file and replace the placeholder with your real key:

```
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

You can get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).

### 6. Run the Streamlit app

```
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🧪 Sample Input

You can test the app using the sample resume provided at:
```
data/sample_resume.txt
```

Simply open the file, copy the text, and paste it into the
"Paste Resume Text" option on the Analyze Resume page.
Then select a target role such as **Machine Learning Engineer** and
click **Analyze Resume**.

---

## 📊 Sample Output

```
Resume Score: 78/100

Strengths:
- Good technical skills section
- Projects are clearly described
- GitHub profile is available

Weak Sections:
- Resume summary is missing
- Internship description could include more measurable results

Missing Sections:
- Professional Summary

Skill Gap Analysis (Target Role: Machine Learning Engineer):
Current Skills: Python, SQL, Machine Learning, Pandas, NumPy, Git
Missing Skills: TensorFlow, Scikit-learn, Statistics, Model Deployment
Recommended Skills: TensorFlow, Scikit-learn, Statistics, Model Deployment

Suggestions:
1. Add a short professional summary at the top of your resume.
2. Learn TensorFlow and Scikit-learn to strengthen your ML skill set.
3. Add measurable results to your internship description.
4. Include a certifications section if you have completed any courses.

Recommended Next Steps:
Priority 1: Learn Scikit-learn basics
Priority 2: Learn model deployment fundamentals
Priority 3: Add a professional summary to your resume
```

---

## 🔮 Future Improvements

- Support for more target roles and industries
- Resume section-by-section rewriting suggestions
- Downloadable PDF improvement report
- Support for DOCX resume uploads
- Multi-language resume support
- ATS (Applicant Tracking System) keyword optimization score

---

## 📝 Notes

- This project uses simple, transparent Python logic to calculate the
  resume score — the AI model is never asked to invent the score.
- If the Gemini API key is missing or invalid, the app will show a
  clear error message instead of crashing.
- If a PDF cannot be read (for example, a scanned image), the app will
  ask you to paste the resume text instead.

---

Built with ❤️ for students, by keeping things simple and easy to understand.
