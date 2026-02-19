from flask import Flask, render_template, request
from nlp_logic import analyze_resume, extract_text_from_pdf

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    text_score = skill_score = overall_score = None
    recommendation = None
    matched = missing = []

    if request.method == 'POST':
        job = request.form['job']

        if 'resume_pdf' in request.files and request.files['resume_pdf'].filename != "":
            pdf_file = request.files['resume_pdf']
            resume = extract_text_from_pdf(pdf_file)
        else:
            resume = request.form['resume']

        text_score, skill_score, overall_score, recommendation, matched, missing = analyze_resume(resume, job)

    return render_template(
        'index.html',
        text_score=text_score,
        skill_score=skill_score,
        overall_score=overall_score,
        recommendation=recommendation,
        matched=matched,
        missing=missing
    )

if __name__ == '__main__':
    app.run(debug=True)
