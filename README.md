# 🚀 ApplySmart-AI  
### AI-Powered Smart Job Application Assistant

ApplySmart-AI is an intelligent job application assistant that helps candidates generate highly personalized, professional job application emails using Artificial Intelligence.

It analyzes:

- 📄 Your uploaded CV  
- 🔗 A job posting URL  
- 🧠 Extracted job requirements  
- 📂 Your portfolio projects  

Then generates a tailored, confident email ready to send to recruiters.

---

## 🌟 Why ApplySmart-AI?

Job hunting is time-consuming. Writing customized emails for every job is repetitive and inefficient.

ApplySmart-AI solves this by:

- Automatically extracting job details
- Matching required skills with your portfolio
- Generating personalized application emails
- Saving hours of manual work

---

# ✨ Key Features

## 📄 1. CV Upload Support
Upload your CV in:
- PDF
- DOCX
- TXT

The system extracts your professional profile automatically.

---

## 🔗 2. Job Link Scraping
Paste any job URL (LinkedIn, company website, etc.).

The system:
- Scrapes job description
- Cleans HTML content
- Extracts structured job details

---

## 🧠 3. AI Job Extraction
Using Groq LLM via LangChain, the system extracts:

- Role
- Company Name
- Required Skills
- Experience
- Responsibilities

---

## 📂 4. Smart Portfolio Matching
Using ChromaDB (Vector Database):

- Matches required skills with your projects
- Retrieves most relevant portfolio links
- Enhances credibility of email

---

## 📧 5. Personalized Email Generation
Generates:

- Professional tone
- Skill-aligned content
- Portfolio references
- Confident closing

---

## 🎨 6. Modern UI (Glassmorphism Design)

- Gradient background
- Transparent glass containers
- Professional SaaS-like interface
- No black & white boring design

---

# 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Core language |
| Streamlit | Web interface |
| LangChain | LLM orchestration |
| Groq API | AI generation |
| ChromaDB | Vector portfolio matching |
| BeautifulSoup | Web scraping |
| PyPDF2 | PDF reading |
| python-docx | DOCX reading |
| Pandas | CSV handling |

---
# 🧠 Architecture Over

User Uploads CV
↓
User Pastes Job Link
↓
Web Scraping (WebBaseLoader)
↓
Text Cleaning
↓
LLM Extracts Job Details
↓
ChromaDB Matches Skills
↓
LLM Generates Email
↓
Professional Output




---

# 📁 Project Structure

ApplySmart-AI/
│
├── main.py # Streamlit UI & App Logic
├── chains.py # LLM Prompt & AI Chains
├── portfolio.py # ChromaDB Vector Matching
├── utils.py # Text Cleaning Functions
├── my_portfolio.csv # Portfolio Skills & Links
├── vectorstore/ # ChromaDB storage
├── .env # Environment variables
└── README.md


---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/ApplySmart-AI.git
cd ApplySmart-AI


# 🧠 Architecture Overview

