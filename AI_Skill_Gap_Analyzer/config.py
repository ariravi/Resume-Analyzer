from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    SECRET_KEY = "change-this-secret-key-before-deployment"
    DATABASE_PATH = str(BASE_DIR / "database" / "skill_gap_analyzer.db")
    JOB_ROLES_PATH = str(BASE_DIR / "data" / "job_roles.json")
    UPLOAD_FOLDER = str(BASE_DIR / "uploads")
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5 MB

