# AI-Based Resume Screening Tool

An AI-powered Flask application for resume parsing and job description matching using NLP. The tool combines keyword scoring and semantic similarity metrics to support efficient candidate shortlisting.

---

## About

AI-Based Resume Screening Tool helps recruiters evaluate resumes faster by extracting text from candidate files and measuring alignment with role requirements.

Core objective:
- Implemented resume parsing and JD matching using keyword scoring and similarity metrics for efficient shortlisting.

---

## Project Overview

Recruiters often spend significant time manually screening resumes. This project automates that first-pass filtering by:

1. Parsing resume content from PDF/DOCX.
2. Cleaning text using NLP preprocessing.
3. Computing keyword overlap with job requirements.
4. Computing semantic similarity via TF-IDF + cosine similarity.
5. Producing a final weighted match score and shortlist category.

### Screenshots

#### Home Page
![Home](screenshots/Home.png)

#### Resume Upload
![Resume upload](screenshots/ResumeUpload.png)

#### Result
![Result](screenshots/Result.png)

---

## Features

- Resume upload support for **PDF** and **DOCX**.
- NLP preprocessing using **NLTK stopword filtering**.
- **Keyword scoring** against known skills.
- **Semantic JD matching** using TF-IDF and cosine similarity.
- Weighted final score:
  - 60% keyword score
  - 40% semantic similarity score
- Candidate categories:
  - Great Match (>= 85%)
  - Good Match (>= 70%)
  - Average Match (>= 40%)
  - Poor Match (< 40%)
- Matched and missing keyword insights for shortlist decisions.
- Clean web UI with fast single-page flow.

---

## Tech Stack

- **Language:** Python
- **Framework:** Flask
- **NLP/ML:** NLTK, scikit-learn
- **Parsing:** PyPDF2, python-docx
- **Frontend:** HTML, CSS

---

## Architecture

- `app.py`: Flask routes and request handling.
- `resume_parser.py`: Resume extraction and text cleaning.
- `matcher.py`: Keyword scoring, cosine similarity, and final weighted scoring.
- `templates/index.html`: UI template.
- `static/style.css`: Styling.

---

## Setup Instructions

### Prerequisites

- Python 3.10+
- pip

### Installation

1. Clone the repository:
```bash
git clone https://github.com/sepalsagar/AI-Based-Resume-Screening-Tool.git
cd AI-Based-Resume-Screening-Tool
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
python app.py
```

4. Open in browser:
```text
http://127.0.0.1:5000
```

---

## Vercel Deployment

This project includes `vercel.json` for direct Flask deployment.

1. Push code to GitHub.
2. Import repository in Vercel.
3. Framework preset: `Other`.
4. Deploy (Vercel will use `app.py` with `@vercel/python`).

For local Vercel preview:
```bash
npm i -g vercel
vercel
```

---

## Input and Output

Input:
- Resume file (`.pdf` or `.docx`)
- Job description text

Output:
- Final match percentage
- Match category
- Keyword score
- Similarity score
- Matched keywords
- Missing keywords

---

## License

This project is licensed under the MIT License.
