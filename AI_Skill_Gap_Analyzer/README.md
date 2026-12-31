# AI-Powered Skill Gap Analyzer & Career Recommendation System

A student project built with Python, Flask, PDF text extraction, rule-based skill recognition, TF-IDF, cosine similarity, Scikit-learn and SQLite.

## Features
- Upload a text-based PDF resume (maximum 5 MB).
- Extract supported technical skills from resume text.
- Compare candidate skills against curated job-role requirements.
- Rank up to five career roles using TF-IDF/cosine similarity blended with skill coverage.
- Display matched skills, missing skills and learning suggestions.
- Save analysis history in a local SQLite database.

## Project structure
- `app.py`: Flask application factory and routes.
- `main.py`: simple run entry point.
- `config.py`: project paths and upload settings.
- `modules/`: resume parsing, skill extraction, skill-gap analysis and recommendations.
- `services/`: connects the analysis pipeline.
- `database/`: SQLite initialization and persistence.
- `data/job_roles.json`: editable job-role and skill dataset.
- `templates/` and `static/`: frontend.
- `tests/`: basic unit tests.

## Setup (Windows PowerShell)
```powershell
cd AI_Skill_Gap_Analyzer
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```
Open `http://127.0.0.1:5000` in your browser.

Alternative:
```powershell
python app.py
```

## Run tests
```powershell
pytest -q
```

## Database
The SQLite database is created automatically at `database/skill_gap_analyzer.db` on first startup. Analysis history is saved in the `analyses` table.

## Customize skills and roles
- Add aliases or canonical skill names in `modules/skill_extractor.py`.
- Edit `data/job_roles.json` to add job roles, descriptions and required skills.
- Keep skill names consistent between the skill dictionary and role dataset.

## Important limitations
- The current PDF parser extracts selectable text. Image-only/scanned resumes require an OCR extension.
- Skill detection uses a curated dictionary, not a trained named-entity recognition model. It can miss skills that are not in the dictionary and may detect a listed skill even when it appears in a project description.
- TF-IDF/cosine similarity is a lightweight text-matching baseline. The displayed score is a ranking aid, not a probability of getting hired.
- This is an educational starter project. Before public deployment, set a secure secret key, disable debug mode, add authentication, stronger file validation, privacy controls and production hosting.

## Troubleshooting
- If `ModuleNotFoundError` appears, activate the virtual environment and run `pip install -r requirements.txt` using the same Python interpreter that starts Flask.
- If job-role data cannot be found, confirm `data/job_roles.json` exists under the project root. This project resolves it using an absolute path from `config.py`.
- If a PDF produces no text, try a text-based PDF rather than a scanned image.
