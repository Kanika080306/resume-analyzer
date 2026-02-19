import re
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Skill list
SKILLS = [
    # =====================
    # Common Engineering Skills
    # =====================
    'problem solving', 'critical thinking', 'communication',
    'teamwork', 'project management',

    # =====================
    # Computer Science / IT
    # =====================
    'python', 'java', 'c', 'c++', 'javascript',
    'data structures', 'algorithms', 'operating systems',
    'computer networks', 'dbms',
    'sql', 'mysql', 'postgresql', 'mongodb',

    # AI / ML / Data Science
    'machine learning', 'deep learning', 'data science',
    'artificial intelligence', 'ai', 'nlp',
    'natural language processing',
    'tf-idf', 'word embeddings', 'sentiment analysis',
    'text preprocessing',

    # Libraries & Frameworks
    'scikit-learn', 'sklearn', 'tensorflow', 'keras',
    'pytorch', 'xgboost', 'nltk', 'spacy',

    # Web & App Development
    'html', 'css', 'javascript', 'react', 'angular',
    'node.js', 'flask', 'django', 'bootstrap',

    # Cloud & DevOps
    'aws', 'azure', 'google cloud', 'gcp',
    'docker', 'kubernetes', 'linux', 'git', 'github',

    # =====================
    # Electronics & Communication (ECE)
    # =====================
    'digital electronics', 'analog electronics',
    'signals and systems', 'vlsi', 'embedded systems',
    'microcontrollers', 'arduino', 'raspberry pi',
    'communication systems',

    # =====================
    # Electrical Engineering (EEE)
    # =====================
    'power systems', 'electrical machines',
    'control systems', 'power electronics',
    'renewable energy', 'smart grid',

    # =====================
    # Mechanical Engineering
    # =====================
    'thermodynamics', 'fluid mechanics',
    'strength of materials', 'manufacturing processes',
    'cad', 'cam', 'cnc',
    'solidworks', 'autocad', 'ansys',

    # =====================
    # Civil Engineering
    # =====================
    'structural analysis', 'geotechnical engineering',
    'transportation engineering',
    'environmental engineering',
    'construction planning',
    'autocad', 'staad pro',

    # =====================
    # Chemical Engineering
    # =====================
    'chemical reaction engineering',
    'mass transfer', 'heat transfer',
    'process control',
    'process simulation', 'aspen',

    # =====================
    # Biotechnology / Biomedical
    # =====================
    'bioinformatics', 'genetics',
    'molecular biology', 'biochemistry',
    'cell culture', 'bioprocess engineering'
]
SKILL_SYNONYMS = {
    'machine learning': ['ml'],
    'deep learning': ['dl'],
    'artificial intelligence': ['ai'],
    'natural language processing': ['nlp'],
    'scikit-learn': ['sklearn'],
    'postgresql': ['postgres'],
    'javascript': ['js'],
    'node.js': ['node'],
    'autocad': ['auto cad'],
    'solidworks': ['solid works']
}


# -------- Utility functions --------

def clean_text(text):
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text.lower()

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

def extract_skills(text):
    text = clean_text(text)
    found_skills = set()

    # Direct skill match
    for skill in SKILLS:
        if skill in text:
            found_skills.add(skill)

    # Synonym handling
    for main_skill, synonyms in SKILL_SYNONYMS.items():
        for synonym in synonyms:
            if synonym in text:
                found_skills.add(main_skill)

    return list(found_skills)


# -------- Main analysis function --------

def analyze_resume(resume_text, job_text):
    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_text)

    # Text similarity (TF-IDF)
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([resume_clean, job_clean])
    text_score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100

    # Skill matching
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched = list(set(resume_skills) & set(job_skills))
    missing = list(set(job_skills) - set(resume_skills))

    if job_skills:
        skill_score = (len(matched) / len(job_skills)) * 100
    else:
        skill_score = 0

    # Overall score
    overall_score = (text_score + skill_score) / 2

    if overall_score >= 70:
        recommendation = "Good Fit for the Job"
    elif overall_score >= 40:
        recommendation = "Partial Fit – Skill Improvement Needed"
    else:
        recommendation = "Not a Good Fit"

    return (
        round(text_score, 2),
        round(skill_score, 2),
        round(overall_score, 2),
        recommendation,
        matched,
        missing
    )
