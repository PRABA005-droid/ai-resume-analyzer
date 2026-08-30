# 📄 AI Resume Analyzer

An AI-powered Resume Analyzer that evaluates resumes using an ATS-style analysis and helps candidates understand how well their resume matches a specific job description.

The application extracts text from uploaded PDF resumes and uses an AI model through the OpenRouter API to generate insights such as ATS score, matching skills, missing skills, and improvement suggestions.

---

##  Features

###  Resume Analysis

Upload your resume in PDF format and receive an AI-generated analysis containing:

* ATS Score
* Resume evaluation
* Matching skills
* Missing skills
* Suggestions for improvement

###  Job Matching

Compare your resume against a specific job description.

The application analyzes:

* Match Score
* Skills that match the job
* Missing skills
* Suggestions to improve your resume for the role

###  PDF Text Extraction

The application uses **PyPDF2** to extract text from uploaded PDF resumes before sending the content for AI analysis.

###  AI-Powered Analysis

The project uses the **OpenRouter API** to communicate with an AI language model and generate the resume analysis.

###  Simple Web Interface

Built using **Streamlit**, allowing the application to run directly in a browser without requiring a separate frontend framework.

---

##  Tech Stack

| Technology     | Purpose                          |
| -------------- | -------------------------------- |
| Python         | Core programming language        |
| Streamlit      | Web application interface        |
| PyPDF2         | PDF text extraction              |
| Requests       | API communication                |
| OpenRouter API | AI-powered resume analysis       |
| Llama 3        | Language model used for analysis |

---

##  Project Structure

```text
ai-resume-analyzer/
│
├── app.py                  # Streamlit application
├── ai_analyzer.py          # AI/OpenRouter API integration
├── text_extracter.py       # PDF text extraction
├── requirements.txt        # Python dependencies
├── .env                    # API credentials (do not upload)
└── README.md               # Project documentation
```

---

##  How It Works

```text
             ┌─────────────────┐
             │  Upload Resume  │
             │      PDF        │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │  PyPDF2 Text    │
             │    Extraction   │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │ Resume Content  │
             │  + Job Details  │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │  OpenRouter AI  │
             │    Analysis     │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │  ATS / Match    │
             │     Report      │
             └─────────────────┘
```

---

## 🔧 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

##  API Configuration

This project requires an OpenRouter API key.

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

**Never commit your `.env` file or API key to GitHub.**

Add this to `.gitignore`:

```text
.env
venv/
__pycache__/
```

---

##  Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will open in your browser.

---

##  Resume Analysis

1. Open **Resume Analysis** from the sidebar.
2. Upload your resume in PDF format.
3. Click **Analyze Resume**.
4. The application extracts the resume text.
5. The extracted content is sent to the AI model.
6. The generated ATS report is displayed on the screen.

Example output:

```text
ATS Score: 78%

Matching Skills:
- Python
- SQL
- Machine Learning
- Data Analysis

Missing Skills:
- Power BI
- Cloud Computing

Suggestions:
- Add measurable achievements to project descriptions.
- Include relevant keywords from the target job.
- Improve the skills section.
```

---

##  Job Matching

The **Job Match** section allows users to compare their resume with a particular job description.

### Steps

1. Select **Job Match** from the sidebar.
2. Upload your resume.
3. Paste the job description.
4. Click **Match Now**.
5. The AI generates a match report.

This helps candidates identify skill gaps before applying for a position.

---

##  AI Prompt

The application instructs the AI model to act as an ATS system and evaluate the resume/job-description combination based on:

* Match Score
* Matching Skills
* Missing Skills
* Suggestions for improvement

This makes the application more useful than simply extracting keywords from a resume.

---

##  Security Considerations

The application uses an external AI API to analyze resume content.

Therefore:

* Never expose your API key.
* Do not commit `.env` to GitHub.
* Avoid uploading resumes containing unnecessary sensitive information.
* API keys should always be stored using environment variables.

---

##  Future Improvements

Possible improvements for future versions include:

*  Skill extraction using NLP
*  Detailed ATS score breakdown
*  Job-specific keyword recommendations
*  Resume section scoring
*  AI-powered resume rewriting
*  Achievement/bullet-point improvement
*  Generate an optimized resume
*  Keyword gap analysis
*  Job description analysis
*  Support for DOCX resumes
*  Visual dashboards
*  Resume version tracking
*  Improved privacy and secure processing
*  Better error handling for API failures

---

##  Project Purpose

This project was developed to explore the practical application of:

* Artificial Intelligence
* Natural Language Processing
* Resume/ATS analysis
* API integration
* PDF processing
* Python web application development

It demonstrates how an AI model can be integrated into a real-world career-oriented application.

---

##  Author

**Prabath M**

B.Tech – Artificial Intelligence & Data Science

---

##  If You Find This Project Useful

Give the repository a ⭐ on GitHub and feel free to contribute improvements!
