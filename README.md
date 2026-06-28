# AI Resume Matcher Agent System

## Overview

AI Resume Matcher is a multi-agent AI application designed to analyze resumes, evaluate them against job descriptions, calculate ATS compatibility scores, identify skill gaps, and generate personalized recommendations for career improvement.

The system uses specialized AI agents to perform resume parsing, job description analysis, ATS scoring, recommendation generation, and professional report creation.

---

## Features

### Resume Analyzer Agent

* Extracts skills, experience, education, and projects from resume PDFs.
* Converts unstructured resume content into structured JSON format.
* Supports automated resume parsing using Large Language Models (LLMs).

### Job Description Agent

* Analyzes job descriptions.
* Extracts required skills, preferred skills, and responsibilities.
* Creates structured job requirement data.

### ATS Matching Agent

* Compares resume data with job requirements.
* Calculates ATS compatibility score.
* Identifies matched and missing skills.
* Performs semantic skill matching.

### Recommendation Agent

* Generates resume improvement suggestions.
* Identifies skill gaps.
* Creates personalized learning roadmaps.
* Provides career development recommendations.

### Report Agent

* Generates a professional final report.
* Summarizes ATS score, strengths, weaknesses, and recommendations.
* Produces recruiter-friendly output.

---

## System Architecture

Resume PDF
↓
Resume Analyzer Agent
↓
Structured Resume Data
↓
ATS Matching Agent ← Job Description Agent ← Job Description
↓
Recommendation Agent
↓
Report Agent
↓
Final Report

---

## Tech Stack

### Programming Language

* Python

### AI & LLM

* Google Gemini
* LangChain

### Data Validation

* Pydantic

### PDF Processing

* PyPDFLoader
* PDF Parsing Utilities

### Similarity & Matching

* Sentence Transformers
* Cosine Similarity

### Report Generation

* ReportLab

---

## Project Structure

```text


AI_Agent/

│
├── app.py
│
├── agents/
│   ├── resume_agent.py
│   ├── job_agent.py
│   ├── ats_agent.py
│   ├── recommendation_agent.py
│   └── report_agent.py
│
├── chains/
│   ├── resume_chain.py
│   ├── jd_chain.py
│   └── recommendation_chain.py
│
├── prompts/
│   ├── resume_prompt.py
│   ├── jd_prompt.py
│   ├── ats_prompt.py
│   └── recommendation_prompt.py
│
├── parser/
│   ├── pdf_parser.py
│   └── text_cleaner.py
│
├── schemas/
│   ├── resume_schema.py
│   ├── job_schema.py
│   └── report_schema.py
│
├── utils/
│   ├── llm.py
│   ├── logger.py
│   └── helpers.py
│
├── reports/
│
├── data/
│
├── requirements.txt
│
└── README.md

---

## Agent Responsibilities

### 1. Resume Analyzer Agent

Input:

* Resume PDF

Output:

```json
{
  "skills": [],
  "experience": [],
  "education": [],
  "projects": []
}
```

Responsibilities:

* Resume text extraction
* Information parsing
* Structured data generation

---

### 2. Job Description Agent

Input:

* Job Description

Output:

```json
{
  "required_skills": [],
  "preferred_skills": [],
  "responsibilities": []
}
```

Responsibilities:

* Job requirement extraction
* Skill categorization
* Responsibility analysis

---

### 3. ATS Matching Agent

Input:

```json
resume_data
job_data
```

Output:

```json
{
  "score": 82,
  "matched_skills": [],
  "missing_skills": []
}
```

Responsibilities:

* Skill comparison
* ATS score calculation
* Gap analysis

---

### 4. Recommendation Agent

Output:

```json
{
  "resume_improvements": [],
  "missing_skills": [],
  "learning_roadmap": []
}
```

Responsibilities:

* Improvement suggestions
* Career guidance
* Learning recommendations

---

### 5. Report Agent

Output:

* Professional ATS Report

Responsibilities:

* Result aggregation
* Report formatting
* Final output generation

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/AI-Resume-Matcher.git
```

### Navigate to Project Directory

```bash
cd AI-Resume-Matcher
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## Running the Project

```bash
python main.py
```

---

## Example Workflow

### Step 1

Upload Resume PDF

### Step 2

Provide Job Description

### Step 3

Resume Analyzer extracts candidate information

### Step 4

Job Description Agent extracts job requirements

### Step 5

ATS Agent calculates compatibility score

### Step 6

Recommendation Agent generates improvement suggestions

### Step 7

Report Agent creates final report

---

## Sample Output

```json
{
  "score": 84,
  "matched_skills": [
    "Python",
    "LangChain",
    "Machine Learning"
  ],
  "missing_skills": [
    "Docker",
    "Kubernetes"
  ]
}
```

---

## Future Improvements

* Multi-language resume support
* Interview preparation agent
* Job recommendation engine
* LinkedIn profile analyzer
* Cover letter generation
* Skill trend analysis
* Real-time job matching

---

## Learning Outcomes

This project demonstrates:

* Agentic AI Design
* Multi-Agent Systems
* LangChain Workflows
* Prompt Engineering
* Resume Parsing
* ATS Scoring Systems
* LLM-Based Information Extraction
* Structured Output Generation
* AI-Powered Career Assistance

---

## Author

Hassan Irfan

AI Engineer | Generative AI | Agentic AI | RAG Systems | LangChain Developer

---

## License

This project is intended for educational and portfolio purposes.
