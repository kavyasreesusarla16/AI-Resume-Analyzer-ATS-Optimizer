# 🤖 AI Resume Analyzer & ATS Optimizer

An AI-powered web application that analyzes resumes against job descriptions and provides an ATS-style evaluation.

## 🚀 Live Demo

https://ai-resume-analyzer-ats-optimizer.onrender.com

## 📌 Features

- 📄 Upload and analyze PDF resumes
- 💼 Compare resumes with job descriptions
- 🎯 Calculate a skill match percentage
- 📊 Generate an ATS-style score
- ✅ Identify matched skills
- ❌ Identify missing skills
- 💡 Provide personalized resume improvement suggestions
- ✨ Improve resume bullet points
- 🌐 Support skills from multiple professional domains

## 🧑‍💻 Supported Domains

The application includes skills from multiple domains, including:

- Software Development & IT
- Artificial Intelligence & Machine Learning
- Data Science & Data Analytics
- Cloud & DevOps
- Accounting & Finance
- Human Resources
- Marketing
- Sales & Business Development
- Project & Operations Management
- Supply Chain & Logistics
- Healthcare
- Engineering
- Design & Creative
- Education
- Legal
- Hospitality

## 🛠️ Technologies Used

- Python
- Flask
- PyPDF2
- HTML
- CSS
- Gunicorn
- Git & GitHub
- Render

## 📂 Project Structure

```text
AI-Resume-Analyzer-ATS-Optimizer/
│
├── app.py
├── requirements.txt
├── README.md
│
├── services/
│   ├── ats_scorer.py
│   ├── resume_improver.py
│   ├── skill_matcher.py
│   └── suggestions.py
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── result.html
    └── improve.html
