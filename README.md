# Resume Analyzer

Resume Analyzer is a web-based application that analyzes resumes uploaded in PDF format and extracts relevant skills using a predefined skill set.

## Features
- Resume upload in PDF format
- Automatic text extraction from resumes
- Skill extraction based on predefined keywords
- Identification of matched and missing skills
- End-to-end analysis pipeline (upload → parse → analyze → output)

## Tech Stack
- Python
- NLP (rule-based + keyword matching)
- PDF parsing libraries
- HTML / CSS (basic frontend, if applicable)

## How It Works
1. User uploads a resume in PDF format
2. Text is extracted from the document
3. Resume content is analyzed against a predefined skill list
4. Extracted skills are displayed to the user

## Limitations
- Skill extraction is limited to a predefined skill set
- Does not currently use advanced ML-based embeddings
- Designed as a functional prototype


## Notes
This project focuses on building a complete resume analysis pipeline and can be extended with advanced NLP or ML techniques.
